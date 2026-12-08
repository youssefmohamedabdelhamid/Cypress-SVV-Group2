package edu.svv.minishop.service;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import org.junit.jupiter.params.provider.ValueSource;

/**
 * White-box unit tests (JUnit 5) for the quantity rule. They complement the black-box Cypress
 * tests: Cypress checks the behaviour through the browser, these tests check the Java class directly.
 */
class QuantityPolicyTest {

    private final QuantityPolicy policy = new QuantityPolicy();

    @ParameterizedTest(name = "quantity {0} -> valid = {1}")
    @CsvSource({"0,false", "1,true", "2,true", "9,true", "10,true", "11,false"})
    void boundaryValues(int quantity, boolean expected) {
        assertEquals(expected, policy.isValid(quantity));
    }

    @Test
    void parsesTrimmedWholeNumbers() {
        assertEquals(7, policy.parseAndValidate(" 7 "));
    }

    @ParameterizedTest
    @ValueSource(strings = {"abc", "2.5", "1e3", "--1"})
    void rejectsNonIntegers(String raw) {
        BusinessException ex = assertThrows(BusinessException.class, () -> policy.parseAndValidate(raw));
        assertEquals("Quantity must be a whole number.", ex.getMessage());
    }

    @Test
    void rejectsBlankInput() {
        assertThrows(BusinessException.class, () -> policy.parseAndValidate("  "));
        assertTrue(policy.rangeMessage().contains("between 1 and 10"));
        assertFalse(policy.isValid(-1));
    }
}
