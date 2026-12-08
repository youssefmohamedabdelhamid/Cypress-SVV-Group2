package edu.svv.minishop.service;

import edu.svv.minishop.cart.CartView;
import edu.svv.minishop.model.CustomerOrder;
import edu.svv.minishop.model.OrderItem;
import edu.svv.minishop.repository.OrderRepository;
import edu.svv.minishop.web.form.CheckoutForm;
import java.time.Clock;
import java.time.LocalDateTime;
import java.util.LinkedHashMap;
import java.util.Map;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

/** Checkout (CHK-01..CHK-06). The purchase is simulated: no payment provider is called. */
@Service
public class CheckoutService {

    public static final String MSG_EMPTY_CART = "Your cart is empty. Add at least one product before checking out.";

    private final CartService cartService;
    private final OrderRepository orders;
    private final Clock clock;

    public CheckoutService(CartService cartService, OrderRepository orders) {
        this.cartService = cartService;
        this.orders = orders;
        this.clock = Clock.systemDefaultZone();
    }

    /** CHK-01: returns field -> message for every invalid field (first failing rule per field). */
    public Map<String, String> validate(CheckoutForm form) {
        Map<String, String> errors = new LinkedHashMap<>();
        String name = InputRules.trim(form.getFullName());
        if (name.isEmpty()) {
            errors.put("fullName", "Full name is required.");
        } else if (name.length() < 2 || name.length() > 60) {
            errors.put("fullName", "Full name must be between 2 and 60 characters.");
        }
        String email = InputRules.trim(form.getEmail());
        if (email.isEmpty()) {
            errors.put("email", "Email is required.");
        } else if (!InputRules.isValidEmail(email)) {
            errors.put("email", "Please enter a valid email address.");
        }
        String address = InputRules.trim(form.getAddress());
        if (address.isEmpty()) {
            errors.put("address", "Address is required.");
        } else if (address.length() < 5 || address.length() > 120) {
            errors.put("address", "Address must be between 5 and 120 characters.");
        }
        String city = InputRules.trim(form.getCity());
        if (city.isEmpty()) {
            errors.put("city", "City is required.");
        } else if (city.length() < 2 || city.length() > 50) {
            errors.put("city", "City must be between 2 and 50 characters.");
        }
        String postal = InputRules.trim(form.getPostalCode());
        if (postal.isEmpty()) {
            errors.put("postalCode", "Postal code is required.");
        } else if (!InputRules.POSTAL_CODE.matcher(postal).matches()) {
            errors.put("postalCode", "Postal code must be exactly 5 digits.");
        }
        String phone = InputRules.trim(form.getPhone()).replace(" ", "");
        if (phone.isEmpty()) {
            errors.put("phone", "Phone number is required.");
        } else if (!InputRules.PHONE.matcher(phone).matches()) {
            errors.put("phone", "Phone number must contain 10 to 15 digits (optional leading +).");
        }
        return errors;
    }

    /**
     * CHK-02..CHK-06: places the (simulated) order, generates its number and clears the cart.
     *
     * @throws BusinessException if the cart is empty or the form is invalid
     */
    @Transactional
    public CustomerOrder placeOrder(CheckoutForm form) {
        if (cartService.isEmpty()) {
            throw new BusinessException(MSG_EMPTY_CART);
        }
        Map<String, String> errors = validate(form);
        if (!errors.isEmpty()) {
            throw new BusinessException(errors.values().iterator().next());
        }
        CartView cart = cartService.view();
        CustomerOrder order = new CustomerOrder(
                InputRules.trim(form.getFullName()), InputRules.trim(form.getEmail()),
                InputRules.trim(form.getAddress()), InputRules.trim(form.getCity()),
                InputRules.trim(form.getPostalCode()), InputRules.trim(form.getPhone()).replace(" ", ""),
                cart.subtotal(), cart.discount(), cart.total(), cart.discountCode(), LocalDateTime.now(clock));
        cart.items().forEach(l -> order.addItem(
                new OrderItem(l.productId(), l.name(), l.unitPrice(), l.quantity(), l.lineTotal())));
        CustomerOrder saved = orders.save(order);
        saved.setOrderNumber(String.format("MS-%06d", saved.getId()));
        cartService.clear();                                  // CHK-06
        return saved;
    }

    public CustomerOrder findOrder(String orderNumber) {
        return orders.findByOrderNumber(orderNumber)
                .orElseThrow(() -> new NotFoundException("Order " + orderNumber + " was not found."));
    }
}
