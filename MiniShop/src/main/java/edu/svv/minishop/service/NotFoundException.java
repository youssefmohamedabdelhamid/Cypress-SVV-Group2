package edu.svv.minishop.service;

/** Thrown when a requested product, cart line or order does not exist. */
public class NotFoundException extends RuntimeException {

    public NotFoundException(String message) {
        super(message);
    }
}
