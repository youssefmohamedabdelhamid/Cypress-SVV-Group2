package edu.svv.minishop;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

/**
 * MiniShop - a small e-commerce web application used as the
 * System Under Test (SUT) for the SVV "Learn &amp; Demo a Testing Tool" project (Cypress).
 */
@SpringBootApplication
public class MiniShopApplication {

    public static void main(String[] args) {
        SpringApplication.run(MiniShopApplication.class, args);
    }
}
