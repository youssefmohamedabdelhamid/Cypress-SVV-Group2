package edu.svv.minishop.web;

import edu.svv.minishop.model.CustomerOrder;
import edu.svv.minishop.service.CartService;
import edu.svv.minishop.service.CheckoutService;
import edu.svv.minishop.service.NotFoundException;
import edu.svv.minishop.web.form.CheckoutForm;
import jakarta.servlet.http.HttpSession;
import java.util.LinkedHashSet;
import java.util.Map;
import java.util.Set;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

/**
 * Cart page, checkout and order confirmation. State transitions:
 * Empty Cart -> Cart with Products -> Checkout -> (Validation Error -> Checkout) -> Order Confirmed -> Empty Cart.
 */
@Controller
public class CheckoutController {

    private static final String MY_ORDERS = "myOrders";

    private final CartService cartService;
    private final CheckoutService checkoutService;

    public CheckoutController(CartService cartService, CheckoutService checkoutService) {
        this.cartService = cartService;
        this.checkoutService = checkoutService;
    }

    /** The cart table itself is rendered by /js/cart.js from GET /api/cart. */
    @GetMapping("/cart")
    public String cart() {
        return "cart";
    }

    @GetMapping("/checkout")
    public String checkoutPage(Model model, HttpSession session, RedirectAttributes redirect) {
        if (cartService.isEmpty()) {                      // invalid transition: Empty Cart -> Checkout
            redirect.addFlashAttribute("error", CheckoutService.MSG_EMPTY_CART);
            return "redirect:/cart";
        }
        CheckoutForm form = new CheckoutForm();
        SessionUser user = (SessionUser) session.getAttribute(SessionUser.SESSION_KEY);
        if (user != null) {
            form.setFullName(user.name());
            form.setEmail(user.email());
        }
        return renderCheckout(model, form, Map.of());
    }

    @PostMapping("/checkout")
    public String placeOrder(@ModelAttribute("form") CheckoutForm form, Model model, HttpSession session,
                             RedirectAttributes redirect) {
        if (cartService.isEmpty()) {
            redirect.addFlashAttribute("error", CheckoutService.MSG_EMPTY_CART);
            return "redirect:/cart";
        }
        Map<String, String> errors = checkoutService.validate(form);
        if (!errors.isEmpty()) {                          // Checkout -> Validation Error
            return renderCheckout(model, form, errors);
        }
        CustomerOrder order = checkoutService.placeOrder(form); // Checkout -> Order Confirmed
        rememberOrder(session, order.getOrderNumber());
        redirect.addFlashAttribute("success", "Thank you! Your order has been placed.");
        return "redirect:/orders/" + order.getOrderNumber();
    }

    @GetMapping("/orders/{orderNumber}")
    public String confirmation(@PathVariable String orderNumber, Model model, HttpSession session) {
        @SuppressWarnings("unchecked")
        Set<String> mine = (Set<String>) session.getAttribute(MY_ORDERS);
        if (mine == null || !mine.contains(orderNumber)) {
            throw new NotFoundException("Order " + orderNumber + " was not found.");
        }
        model.addAttribute("order", checkoutService.findOrder(orderNumber));
        return "confirmation";
    }

    private String renderCheckout(Model model, CheckoutForm form, Map<String, String> errors) {
        model.addAttribute("form", form);
        model.addAttribute("errors", errors);
        model.addAttribute("cart", cartService.view());
        return "checkout";
    }

    @SuppressWarnings("unchecked")
    private void rememberOrder(HttpSession session, String orderNumber) {
        Set<String> mine = (Set<String>) session.getAttribute(MY_ORDERS);
        if (mine == null) {
            mine = new LinkedHashSet<>();
        }
        mine.add(orderNumber);
        session.setAttribute(MY_ORDERS, mine);
    }
}
