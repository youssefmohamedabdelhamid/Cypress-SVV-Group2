package edu.svv.minishop.service;

/**
 * Thrown when a business rule is violated (invalid quantity, empty cart, invalid discount code...).
 * The message is shown to the user as-is.
 */
public class BusinessException extends RuntimeException {

    public BusinessException(String message) {
        super(message);
    }
}
