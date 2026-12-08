package edu.svv.minishop.cart;

import java.io.Serializable;
import java.math.BigDecimal;

/** One product line in the session shopping cart. */
public class CartLine implements Serializable {

    private final Long productId;
    private final String name;
    private final BigDecimal unitPrice;
    private final String imageUrl;
    private int quantity;

    public CartLine(Long productId, String name, BigDecimal unitPrice, String imageUrl, int quantity) {
        this.productId = productId;
        this.name = name;
        this.unitPrice = unitPrice;
        this.imageUrl = imageUrl;
        this.quantity = quantity;
    }

    /** unitPrice x quantity, always with 2 decimal places. */
    public BigDecimal getLineTotal() {
        return unitPrice.multiply(BigDecimal.valueOf(quantity)).setScale(2, java.math.RoundingMode.HALF_UP);
    }

    public Long getProductId() { return productId; }
    public String getName() { return name; }
    public BigDecimal getUnitPrice() { return unitPrice; }
    public String getImageUrl() { return imageUrl; }
    public int getQuantity() { return quantity; }
    void setQuantity(int quantity) { this.quantity = quantity; }
}
