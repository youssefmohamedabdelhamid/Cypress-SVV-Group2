package edu.svv.minishop.service;

import org.springframework.stereotype.Component;

/**
 * Business rule CART-05: a cart line quantity must be a whole number between 1 and 10 inclusive.
 *
 * <p>This is the single place where the quantity range is checked. It is also where the
 * deliberate off-by-one defect is introduced on the {@code demo/defect-quantity-boundary}
 * Git branch (see Testing/Defect_Reports/DEF-001).</p>
 */
@Component
public class QuantityPolicy {

    public static final int MIN_QUANTITY = 1;
    public static final int MAX_QUANTITY = 10;

    /**
     * !!! DELIBERATELY DEFECTIVE VERSION - DEF-001 (failure demonstration branch only) !!!
     * Requirement CART-05 is 1 <= quantity <= 10, but this uses "<" instead of "<=",
     * so the valid upper boundary 10 is rejected (off-by-one boundary defect).
     */
    public boolean isValid(int quantity) {
        return quantity >= MIN_QUANTITY && quantity < MAX_QUANTITY;
    }

    /**
     * Parses raw user input ("3", " 7 ", "abc", "2.5", "") into a validated quantity.
     *
     * @throws BusinessException with a user-facing message if the input is not acceptable
     */
    public int parseAndValidate(String raw) {
        if (raw == null || raw.isBlank()) {
            throw new BusinessException("Please enter a quantity.");
        }
        String value = raw.trim();
        if (!value.matches("-?\\d{1,9}")) {
            throw new BusinessException("Quantity must be a whole number.");
        }
        int quantity = Integer.parseInt(value);
        if (!isValid(quantity)) {
            throw new BusinessException(rangeMessage());
        }
        return quantity;
    }

    public String rangeMessage() {
        return "Quantity must be between " + MIN_QUANTITY + " and " + MAX_QUANTITY + ".";
    }
}
