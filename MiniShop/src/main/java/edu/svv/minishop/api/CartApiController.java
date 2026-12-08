package edu.svv.minishop.api;

import edu.svv.minishop.cart.CartView;
import edu.svv.minishop.service.CartService;
import java.util.Map;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/**
 * JSON API used by the cart page JavaScript (and by Cypress cy.request()/cy.intercept() tests).
 * Quantities are accepted as raw text so the Java backend - not the browser - decides what is valid.
 */
@RestController
@RequestMapping("/api/cart")
public class CartApiController {

    private final CartService cartService;

    public CartApiController(CartService cartService) {
        this.cartService = cartService;
    }

    @GetMapping
    public CartView get() {
        return cartService.view();
    }

    /** Body: {"productId": 1, "quantity": "2"} */
    @PostMapping("/items")
    public CartView add(@RequestBody Map<String, Object> body) {
        return cartService.addProduct(toLong(body.get("productId")), asText(body.get("quantity")));
    }

    /** Body: {"quantity": "5"} */
    @PutMapping("/items/{productId}")
    public CartView update(@PathVariable Long productId, @RequestBody Map<String, Object> body) {
        return cartService.updateQuantity(productId, asText(body.get("quantity")));
    }

    @DeleteMapping("/items/{productId}")
    public CartView remove(@PathVariable Long productId) {
        return cartService.removeProduct(productId);
    }

    /** Body: {"code": "SAVE10"} */
    @PostMapping("/discount")
    public CartView applyDiscount(@RequestBody Map<String, Object> body) {
        return cartService.applyDiscount(asText(body.get("code")));
    }

    @DeleteMapping("/discount")
    public CartView removeDiscount() {
        return cartService.removeDiscount();
    }

    private static String asText(Object value) {
        return value == null ? null : value.toString();
    }

    private static Long toLong(Object value) {
        if (value == null) {
            throw new edu.svv.minishop.service.BusinessException("productId is required.");
        }
        try {
            return Long.valueOf(value.toString());
        } catch (NumberFormatException e) {
            throw new edu.svv.minishop.service.BusinessException("productId must be a number.");
        }
    }
}
