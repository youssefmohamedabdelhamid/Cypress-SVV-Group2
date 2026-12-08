package edu.svv.minishop.web.form;

/** Data entered on the login page (also accepted as JSON by POST /api/auth/login). */
public class LoginForm {

    private String email = "";
    private String password = "";

    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }
    public String getPassword() { return password; }
    public void setPassword(String password) { this.password = password; }
}
