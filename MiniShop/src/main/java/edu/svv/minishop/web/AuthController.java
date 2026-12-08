package edu.svv.minishop.web;

import edu.svv.minishop.model.User;
import edu.svv.minishop.service.InputRules;
import edu.svv.minishop.service.UserService;
import edu.svv.minishop.web.form.LoginForm;
import edu.svv.minishop.web.form.RegistrationForm;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpSession;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Optional;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

/** Registration, login and logout pages (REG-*, LOG-*). */
@Controller
public class AuthController {

    private final UserService userService;

    public AuthController(UserService userService) {
        this.userService = userService;
    }

    @GetMapping("/register")
    public String registerPage(Model model) {
        model.addAttribute("form", new RegistrationForm());
        model.addAttribute("errors", Map.of());
        return "register";
    }

    @PostMapping("/register")
    public String register(@ModelAttribute("form") RegistrationForm form, Model model, RedirectAttributes redirect) {
        Map<String, String> errors = userService.validateRegistration(form);
        if (!errors.isEmpty()) {
            form.setPassword("");
            form.setConfirmPassword("");
            model.addAttribute("errors", errors);
            return "register";
        }
        User user = userService.register(form);
        redirect.addFlashAttribute("success", "Registration successful! You can now log in, " + user.getName() + ".");
        redirect.addFlashAttribute("registeredEmail", user.getEmail());
        return "redirect:/login";
    }

    @GetMapping("/login")
    public String loginPage(Model model, HttpServletRequest request) {
        LoginForm form = new LoginForm();
        Object registered = model.getAttribute("registeredEmail");
        if (registered != null) {
            form.setEmail(registered.toString());
        }
        if (request.getParameter("logout") != null) {
            model.addAttribute("success", "You have been logged out.");
        }
        model.addAttribute("form", form);
        model.addAttribute("errors", Map.of());
        return "login";
    }

    @PostMapping("/login")
    public String login(@ModelAttribute("form") LoginForm form, Model model, HttpServletRequest request,
                        RedirectAttributes redirect) {
        Map<String, String> errors = new LinkedHashMap<>();
        if (InputRules.isBlank(form.getEmail())) {
            errors.put("email", "Email is required.");
        }
        if (form.getPassword() == null || form.getPassword().isEmpty()) {
            errors.put("password", "Password is required.");
        }
        Optional<User> user = errors.isEmpty()
                ? userService.authenticate(form.getEmail(), form.getPassword())
                : Optional.empty();
        if (user.isEmpty()) {
            if (errors.isEmpty()) {
                model.addAttribute("error", "Invalid email or password.");
            }
            form.setPassword("");
            model.addAttribute("errors", errors);
            return "login";
        }
        // Keep the cart but issue a fresh session id (protects against session fixation).
        request.changeSessionId();
        HttpSession session = request.getSession();
        User u = user.get();
        session.setAttribute(SessionUser.SESSION_KEY, new SessionUser(u.getId(), u.getName(), u.getEmail()));
        redirect.addFlashAttribute("success", "Welcome back, " + u.getName() + "!");
        return "redirect:/";
    }

    @PostMapping("/logout")
    public String logout(HttpSession session) {
        session.invalidate();
        return "redirect:/login?logout";
    }
}
