package edu.svv.minishop.service;

import java.util.regex.Pattern;

/** Shared input validation rules used by the registration, login and checkout services. */
public final class InputRules {

    public static final int PASSWORD_MIN = 8;
    public static final int PASSWORD_MAX = 20;
    public static final int NAME_MIN = 2;
    public static final int NAME_MAX = 50;

    /** local-part@domain.tld with a TLD of at least 2 letters. */
    public static final Pattern EMAIL =
            Pattern.compile("^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\\.[A-Za-z0-9-]+)*\\.[A-Za-z]{2,}$");
    public static final Pattern POSTAL_CODE = Pattern.compile("^\\d{5}$");
    public static final Pattern PHONE = Pattern.compile("^\\+?\\d{10,15}$");

    private InputRules() {
    }

    public static boolean isBlank(String value) {
        return value == null || value.isBlank();
    }

    public static String trim(String value) {
        return value == null ? "" : value.trim();
    }

    public static boolean isValidEmail(String email) {
        String value = trim(email);
        return value.length() <= 100 && EMAIL.matcher(value).matches();
    }

    /** REG-04: the password length must be within 8..20 characters (inclusive). */
    public static boolean isValidPasswordLength(String password) {
        int length = password == null ? 0 : password.length();
        return length >= PASSWORD_MIN && length <= PASSWORD_MAX;
    }
}
