package edu.svv.minishop.service;

import edu.svv.minishop.model.User;
import edu.svv.minishop.repository.UserRepository;
import edu.svv.minishop.web.form.RegistrationForm;
import java.util.LinkedHashMap;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.stereotype.Service;

/** Registration (REG-01..REG-06) and authentication (LOG-01..LOG-02) logic. */
@Service
public class UserService {

    public static final String MSG_DUPLICATE = "An account with this email already exists.";

    private final UserRepository users;
    private final BCryptPasswordEncoder encoder = new BCryptPasswordEncoder();

    public UserService(UserRepository users) {
        this.users = users;
    }

    /**
     * Validates registration data. Returns field -> message for every invalid field
     * (empty map when the data is valid). Only the first failing rule of each field is reported.
     */
    public Map<String, String> validateRegistration(RegistrationForm form) {
        Map<String, String> errors = new LinkedHashMap<>();

        String name = InputRules.trim(form.getName());
        if (name.isEmpty()) {
            errors.put("name", "Name is required.");
        } else if (name.length() < InputRules.NAME_MIN || name.length() > InputRules.NAME_MAX) {
            errors.put("name", "Name must be between 2 and 50 characters.");
        }

        String email = InputRules.trim(form.getEmail());
        if (email.isEmpty()) {
            errors.put("email", "Email is required.");
        } else if (!InputRules.isValidEmail(email)) {
            errors.put("email", "Please enter a valid email address.");
        } else if (users.existsByEmail(email.toLowerCase(Locale.ROOT))) {
            errors.put("email", MSG_DUPLICATE);
        }

        String password = form.getPassword() == null ? "" : form.getPassword();
        if (password.isEmpty()) {
            errors.put("password", "Password is required.");
        } else if (!InputRules.isValidPasswordLength(password)) {
            errors.put("password", "Password must be between 8 and 20 characters.");
        }

        String confirm = form.getConfirmPassword() == null ? "" : form.getConfirmPassword();
        if (confirm.isEmpty()) {
            errors.put("confirmPassword", "Please confirm your password.");
        } else if (!confirm.equals(password)) {
            errors.put("confirmPassword", "Passwords do not match.");
        }
        return errors;
    }

    /** Creates the account. Callers must have validated the form first. */
    public User register(RegistrationForm form) {
        Map<String, String> errors = validateRegistration(form);
        if (!errors.isEmpty()) {
            throw new BusinessException(errors.values().iterator().next());
        }
        String email = InputRules.trim(form.getEmail()).toLowerCase(Locale.ROOT);
        return users.save(new User(InputRules.trim(form.getName()), email, encoder.encode(form.getPassword())));
    }

    /** LOG-01 / LOG-02: returns the user only when e-mail and password both match. */
    public Optional<User> authenticate(String email, String password) {
        if (InputRules.isBlank(email) || password == null || password.isEmpty()) {
            return Optional.empty();
        }
        return users.findByEmail(InputRules.trim(email).toLowerCase(Locale.ROOT))
                .filter(u -> encoder.matches(password, u.getPasswordHash()));
    }

    public String hash(String rawPassword) {
        return encoder.encode(rawPassword);
    }
}
