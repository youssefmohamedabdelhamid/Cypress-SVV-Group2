package edu.svv.minishop.cart;

import java.io.Serializable;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import org.springframework.stereotype.Component;
import org.springframework.web.context.annotation.SessionScope;

/**
 * The shopping cart of the current HTTP session. One instance exists per browser session,
 * so every Cypress test (which starts with fresh cookies) begins with an empty cart.
 * Business rules are enforced by {@code CartService}; this class only stores state.
 */
@Component
@SessionScope
public class ShoppingCart implements Serializable {

    private final Map<Long, CartLine> lines = new LinkedHashMap<>();
    private String appliedDiscountCode;

    public List<CartLine> getLines() {
        return new ArrayList<>(lines.values());
    }

    public CartLine getLine(Long productId) {
        return lines.get(productId);
    }

    public void putLine(CartLine line) {
        lines.put(line.getProductId(), line);
    }

    public void setQuantity(Long productId, int quantity) {
        lines.get(productId).setQuantity(quantity);
    }

    public void removeLine(Long productId) {
        lines.remove(productId);
    }

    public boolean isEmpty() {
        return lines.isEmpty();
    }

    /** Total number of units (sum of quantities), shown in the header badge. */
    public int getItemCount() {
        return lines.values().stream().mapToInt(CartLine::getQuantity).sum();
    }

    public BigDecimal getSubtotal() {
        return lines.values().stream()
                .map(CartLine::getLineTotal)
                .reduce(BigDecimal.ZERO, BigDecimal::add)
                .setScale(2, RoundingMode.HALF_UP);
    }

    public String getAppliedDiscountCode() { return appliedDiscountCode; }
    public void setAppliedDiscountCode(String code) { this.appliedDiscountCode = code; }

    public void clear() {
        lines.clear();
        appliedDiscountCode = null;
    }
}
