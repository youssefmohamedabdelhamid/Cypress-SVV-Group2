package edu.svv.minishop.service;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import java.math.BigDecimal;
import org.junit.jupiter.api.Test;

/** White-box unit tests for the SAVE10 decision table and the monetary calculation. */
class DiscountServiceTest {

    private final DiscountService service = new DiscountService();

    @Test
    void ruleR1ValidCodeAndMinimumSubtotalIsAccepted() {
        assertEquals("SAVE10", service.validateApplication(" save10 ", new BigDecimal("100.00"), null));
    }

    @Test
    void ruleR2ValidCodeBelowMinimumIsRejected() {
        BusinessException ex = assertThrows(BusinessException.class,
                () -> service.validateApplication("SAVE10", new BigDecimal("99.99"), null));
        assertEquals(DiscountService.MSG_MINIMUM, ex.getMessage());
    }

    @Test
    void rulesR3AndR4InvalidCodeIsRejectedWhateverTheSubtotal() {
        for (String subtotal : new String[] {"150.00", "20.00"}) {
            BusinessException ex = assertThrows(BusinessException.class,
                    () -> service.validateApplication("SAVE20", new BigDecimal(subtotal), null));
            assertEquals(DiscountService.MSG_INVALID, ex.getMessage());
        }
    }

    @Test
    void codeCannotBeAppliedTwice() {
        BusinessException ex = assertThrows(BusinessException.class,
                () -> service.validateApplication("SAVE10", new BigDecimal("150.00"), "SAVE10"));
        assertEquals(DiscountService.MSG_ALREADY_APPLIED, ex.getMessage());
    }

    @Test
    void discountIsRoundedHalfUpToCents() {
        assertEquals(new BigDecimal("13.33"), service.calculateDiscount(new BigDecimal("133.32"), "SAVE10"));
        assertEquals(new BigDecimal("12.50"), service.calculateDiscount(new BigDecimal("124.99"), "SAVE10"));
        assertEquals(new BigDecimal("0.00"), service.calculateDiscount(new BigDecimal("99.99"), "SAVE10"));
    }
}
