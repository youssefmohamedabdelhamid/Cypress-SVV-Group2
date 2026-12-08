package edu.svv.minishop.service;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.Locale;
import org.springframework.stereotype.Service;

/**
 * Discount rules (DISC-01..DISC-07). Decision table:
 *
 * <pre>
 *                          R1     R2     R3     R4
 * C1 code is SAVE10        T      T      F      F
 * C2 subtotal >= $100.00   T      F      T      F
 * -------------------------------------------------
 * A1 apply 10% discount    X
 * A2 "minimum subtotal"           X
 * A3 "invalid code"                      X      X
 * </pre>
 */
@Service
public class DiscountService {

    public static final String SAVE10 = "SAVE10";
    public static final BigDecimal RATE = new BigDecimal("0.10");
    public static final BigDecimal MINIMUM_SUBTOTAL = new BigDecimal("100.00");

    public static final String MSG_EMPTY = "Please enter a discount code.";
    public static final String MSG_INVALID = "Invalid discount code.";
    public static final String MSG_ALREADY_APPLIED = "Discount code SAVE10 has already been applied.";
    public static final String MSG_MINIMUM = "SAVE10 requires an order subtotal of at least $100.00.";
    public static final String MSG_APPLIED = "Discount code SAVE10 applied: 10% off your order.";
    public static final String MSG_AUTO_REMOVED =
            "Discount SAVE10 was removed because the subtotal is now below $100.00.";

    /** Normalises user input: trims and upper-cases, so " save10 " is accepted. */
    public String normalize(String code) {
        return code == null ? "" : code.trim().toUpperCase(Locale.ROOT);
    }

    public boolean isValidCode(String code) {
        return SAVE10.equals(normalize(code));
    }

    public boolean meetsMinimum(BigDecimal subtotal) {
        return subtotal.compareTo(MINIMUM_SUBTOTAL) >= 0;
    }

    /**
     * Validates an attempt to apply {@code code}. Returns the normalised code when the discount may be
     * applied, otherwise throws a {@link BusinessException} with the reason.
     */
    public String validateApplication(String code, BigDecimal subtotal, String alreadyAppliedCode) {
        String normalized = normalize(code);
        if (normalized.isEmpty()) {
            throw new BusinessException(MSG_EMPTY);
        }
        if (!isValidCode(normalized)) {            // C1 = F  -> rules R3, R4
            throw new BusinessException(MSG_INVALID);
        }
        if (normalized.equals(alreadyAppliedCode)) { // DISC-05: no repeated application
            throw new BusinessException(MSG_ALREADY_APPLIED);
        }
        if (!meetsMinimum(subtotal)) {               // C1 = T, C2 = F -> rule R2
            throw new BusinessException(MSG_MINIMUM);
        }
        return normalized;                           // C1 = T, C2 = T -> rule R1
    }

    /** 10% of the subtotal, rounded half-up to cents. Zero when no code is applied. */
    public BigDecimal calculateDiscount(BigDecimal subtotal, String appliedCode) {
        if (appliedCode == null || !meetsMinimum(subtotal)) {
            return BigDecimal.ZERO.setScale(2);
        }
        return subtotal.multiply(RATE).setScale(2, RoundingMode.HALF_UP);
    }
}
