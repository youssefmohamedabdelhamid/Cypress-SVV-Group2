package edu.svv.minishop.web;

import java.io.Serializable;

/** The logged-in user, stored in the HTTP session under {@link #SESSION_KEY}. */
public record SessionUser(Long id, String name, String email) implements Serializable {

    public static final String SESSION_KEY = "currentUser";
}
