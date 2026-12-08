package edu.svv.minishop.cart;

import java.math.BigDecimal;
import java.util.List;

/** Read-only snapshot of the cart with all monetary values calculated (returned by the REST API). */
public record CartView(
        List<Line> items,
        int itemCount,
        BigDecimal subtotal,
        String discountCode,
        BigDecimal discount,
        BigDecimal total,
        String message) {

    public record Line(Long productId, String name, String imageUrl, BigDecimal unitPrice,
                       int quantity, BigDecimal lineTotal) {
    }

    public boolean isEmpty() {
        return items.isEmpty();
    }
}
