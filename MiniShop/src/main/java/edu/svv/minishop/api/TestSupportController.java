package edu.svv.minishop.api;

import edu.svv.minishop.config.DataSeeder;
import edu.svv.minishop.repository.OrderRepository;
import java.util.Map;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/**
 * Test-environment only: restores the deterministic seed data so each Cypress test is isolated.
 * Enabled by minishop.test-support.enabled=true (set in application.properties for this local demo).
 */
@RestController
@RequestMapping("/api/test")
@ConditionalOnProperty(name = "minishop.test-support.enabled", havingValue = "true")
public class TestSupportController {

    private final DataSeeder seeder;
    private final OrderRepository orders;

    public TestSupportController(DataSeeder seeder, OrderRepository orders) {
        this.seeder = seeder;
        this.orders = orders;
    }

    @PostMapping("/reset")
    public Map<String, String> reset() {
        seeder.reset();
        return Map.of("status", "reset");
    }

    /** Number of stored orders - lets tests prove that an invalid transition created no order. */
    @GetMapping("/orders/count")
    public Map<String, Long> orderCount() {
        return Map.of("count", orders.count());
    }
}
