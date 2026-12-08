package edu.svv.minishop.service;

import edu.svv.minishop.cart.CartLine;
import edu.svv.minishop.cart.CartView;
import edu.svv.minishop.cart.ShoppingCart;
import edu.svv.minishop.model.Product;
import edu.svv.minishop.repository.ProductRepository;
import java.math.BigDecimal;
import java.util.List;
import org.springframework.stereotype.Service;

/** Shopping cart business logic (CART-01..CART-07, DISC-07). */
@Service
public class CartService {

    private final ShoppingCart cart;
    private final ProductRepository products;
    private final QuantityPolicy quantityPolicy;
    private final DiscountService discountService;

    public CartService(ShoppingCart cart, ProductRepository products, QuantityPolicy quantityPolicy,
                       DiscountService discountService) {
        this.cart = cart;
        this.products = products;
        this.quantityPolicy = quantityPolicy;
        this.discountService = discountService;
    }

    /** CART-01: adds a product. Adding a product already in the cart increases its quantity. */
    public CartView addProduct(Long productId, String rawQuantity) {
        Product product = products.findById(productId)
                .orElseThrow(() -> new NotFoundException("Product " + productId + " does not exist."));
        int quantity = quantityPolicy.parseAndValidate(rawQuantity);
        CartLine existing = cart.getLine(productId);
        if (existing == null) {
            cart.putLine(new CartLine(product.getId(), product.getName(), product.getPrice(),
                    product.getImageUrl(), quantity));
            return view(product.getName() + " was added to your cart.");
        }
        int newQuantity = existing.getQuantity() + quantity;
        if (!quantityPolicy.isValid(newQuantity)) {
            throw new BusinessException("You can have at most " + QuantityPolicy.MAX_QUANTITY + " units of "
                    + product.getName() + " in your cart (currently " + existing.getQuantity() + ").");
        }
        cart.setQuantity(productId, newQuantity);
        return view(product.getName() + " quantity updated to " + newQuantity + ".");
    }

    /** CART-03 / CART-05 / CART-06: changes the quantity of an existing line. */
    public CartView updateQuantity(Long productId, String rawQuantity) {
        CartLine line = requireLine(productId);
        int quantity = quantityPolicy.parseAndValidate(rawQuantity);
        cart.setQuantity(productId, quantity);
        return view(revalidateDiscount(line.getName() + " quantity updated to " + quantity + "."));
    }

    /** CART-02 */
    public CartView removeProduct(Long productId) {
        CartLine line = requireLine(productId);
        cart.removeLine(productId);
        return view(revalidateDiscount(line.getName() + " was removed from your cart."));
    }

    /** DISC-01..DISC-05 */
    public CartView applyDiscount(String code) {
        String normalized = discountService.validateApplication(code, cart.getSubtotal(),
                cart.getAppliedDiscountCode());
        cart.setAppliedDiscountCode(normalized);
        return view(DiscountService.MSG_APPLIED);
    }

    public CartView removeDiscount() {
        cart.setAppliedDiscountCode(null);
        return view("Discount code removed.");
    }

    public CartView view() {
        return view(null);
    }

    public CartView view(String message) {
        BigDecimal subtotal = cart.getSubtotal();
        BigDecimal discount = discountService.calculateDiscount(subtotal, cart.getAppliedDiscountCode());
        List<CartView.Line> lines = cart.getLines().stream()
                .map(l -> new CartView.Line(l.getProductId(), l.getName(), l.getImageUrl(), l.getUnitPrice(),
                        l.getQuantity(), l.getLineTotal()))
                .toList();
        return new CartView(lines, cart.getItemCount(), subtotal, cart.getAppliedDiscountCode(), discount,
                subtotal.subtract(discount), message);
    }

    public boolean isEmpty() {
        return cart.isEmpty();
    }

    public int itemCount() {
        return cart.getItemCount();
    }

    public void clear() {
        cart.clear();
    }

    /** DISC-07: an applied code is dropped if the subtotal falls below the minimum. */
    private String revalidateDiscount(String message) {
        if (cart.getAppliedDiscountCode() != null && !discountService.meetsMinimum(cart.getSubtotal())) {
            cart.setAppliedDiscountCode(null);
            return message + " " + DiscountService.MSG_AUTO_REMOVED;
        }
        return message;
    }

    private CartLine requireLine(Long productId) {
        CartLine line = cart.getLine(productId);
        if (line == null) {
            throw new NotFoundException("Product " + productId + " is not in your cart.");
        }
        return line;
    }
}
