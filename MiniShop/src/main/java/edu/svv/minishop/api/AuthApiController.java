package edu.svv.minishop.api;

import edu.svv.minishop.model.User;
import edu.svv.minishop.service.UserService;
import edu.svv.minishop.web.SessionUser;
import edu.svv.minishop.web.form.LoginForm;
import edu.svv.minishop.web.form.RegistrationForm;
import jakarta.servlet.http.HttpServletRequest;
import java.util.Map;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/** JSON registration / login endpoints (same business rules as the HTML forms). */
@RestController
@RequestMapping("/api/auth")
public class AuthApiController {

    private final UserService userService;

    public AuthApiController(UserService userService) {
        this.userService = userService;
    }

    @PostMapping("/register")
    public ResponseEntity<Map<String, Object>> register(@RequestBody RegistrationForm form) {
        Map<String, String> errors = userService.validateRegistration(form);
        if (errors.containsValue(UserService.MSG_DUPLICATE)) {
            return ResponseEntity.status(HttpStatus.CONFLICT).body(Map.of("errors", errors));
        }
        if (!errors.isEmpty()) {
            return ResponseEntity.badRequest().body(Map.of("errors", errors));
        }
        User user = userService.register(form);
        return ResponseEntity.status(HttpStatus.CREATED)
                .body(Map.of("id", user.getId(), "name", user.getName(), "email", user.getEmail()));
    }

    @PostMapping("/login")
    public ResponseEntity<Map<String, Object>> login(@RequestBody LoginForm form, HttpServletRequest request) {
        return userService.authenticate(form.getEmail(), form.getPassword())
                .<ResponseEntity<Map<String, Object>>>map(u -> {
                    request.getSession().setAttribute(SessionUser.SESSION_KEY,
                            new SessionUser(u.getId(), u.getName(), u.getEmail()));
                    return ResponseEntity.ok(Map.of("name", u.getName(), "email", u.getEmail()));
                })
                .orElseGet(() -> ResponseEntity.status(HttpStatus.UNAUTHORIZED)
                        .body(Map.of("error", "Invalid email or password.")));
    }

    @GetMapping("/me")
    public ResponseEntity<Object> me(HttpServletRequest request) {
        var session = request.getSession(false);
        Object user = session == null ? null : session.getAttribute(SessionUser.SESSION_KEY);
        return user == null
                ? ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of("error", "Not logged in."))
                : ResponseEntity.ok(user);
    }
}
