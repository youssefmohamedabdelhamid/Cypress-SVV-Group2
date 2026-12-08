package edu.svv.minishop.web;

import edu.svv.minishop.service.CartService;
import jakarta.servlet.http.HttpSession;
import org.springframework.web.bind.annotation.ControllerAdvice;
import org.springframework.web.bind.annotation.ModelAttribute;

/** Adds the logged-in user and the cart badge count to every Thymeleaf page. */
@ControllerAdvice(basePackages = "edu.svv.minishop.web")
public class GlobalModelAdvice {

    private final CartService cartService;

    public GlobalModelAdvice(CartService cartService) {
        this.cartService = cartService;
    }

    @ModelAttribute("currentUser")
    public SessionUser currentUser(HttpSession session) {
        return (SessionUser) session.getAttribute(SessionUser.SESSION_KEY);
    }

    @ModelAttribute("cartCount")
    public int cartCount() {
        return cartService.itemCount();
    }
}
