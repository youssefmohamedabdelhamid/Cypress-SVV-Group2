package edu.svv.minishop.config;

import edu.svv.minishop.model.Product;
import edu.svv.minishop.model.User;
import edu.svv.minishop.repository.OrderRepository;
import edu.svv.minishop.repository.ProductRepository;
import edu.svv.minishop.repository.UserRepository;
import edu.svv.minishop.service.UserService;
import java.math.BigDecimal;
import java.util.List;
import org.springframework.boot.context.event.ApplicationReadyEvent;
import org.springframework.context.event.EventListener;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

/**
 * Loads the deterministic seed data: 14 products with fixed ids and prices, and one demo account.
 * The same method is used by POST /api/test/reset so every Cypress test starts from identical data.
 */
@Component
public class DataSeeder {

    public static final String DEMO_NAME = "Demo Customer";
    public static final String DEMO_EMAIL = "demo@minishop.test";
    public static final String DEMO_PASSWORD = "Demo@1234";

    private final ProductRepository products;
    private final UserRepository users;
    private final OrderRepository orders;
    private final UserService userService;

    public DataSeeder(ProductRepository products, UserRepository users, OrderRepository orders,
                      UserService userService) {
        this.products = products;
        this.users = users;
        this.orders = orders;
        this.userService = userService;
    }

    @EventListener(ApplicationReadyEvent.class)
    public void onStartup() {
        reset();
    }

    @Transactional
    public void reset() {
        orders.deleteAll();
        users.deleteAll();
        products.deleteAll();
        products.saveAll(seedProducts());
        users.save(new User(DEMO_NAME, DEMO_EMAIL, userService.hash(DEMO_PASSWORD)));
    }

    /** Prices are chosen so the $100.00 discount boundary can be hit exactly (99.99 / 100.00 / 100.01). */
    static List<Product> seedProducts() {
        return List.of(
                p(1, "Wireless Mouse", "Ergonomic 2.4 GHz wireless mouse with silent clicks and 18-month battery life.",
                        "Electronics", "25.00", "mouse"),
                p(2, "Mechanical Keyboard", "Compact 87-key mechanical keyboard with hot-swappable brown switches.",
                        "Electronics", "100.00", "keyboard"),
                p(3, "Bluetooth Speaker", "Portable waterproof speaker with 360-degree sound and 12-hour playtime.",
                        "Electronics", "99.99", "speaker"),
                p(4, "USB-C Charger 65W", "Fast GaN charger for laptops, tablets and phones with foldable plug.",
                        "Electronics", "39.90", "charger"),
                p(5, "Noise-Cancelling Headphones", "Over-ear headphones with active noise cancelling and 30-hour battery.",
                        "Electronics", "149.00", "headphones"),
                p(6, "Java Programming Guide", "A practical guide to modern Java 21: records, streams and virtual threads.",
                        "Books", "37.50", "book-java"),
                p(7, "Software Testing Fundamentals", "Covers equivalence partitioning, boundary values, decision tables and more.",
                        "Books", "42.00", "book-testing"),
                p(8, "Agile Projects Handbook", "Scrum and Kanban explained with real project case studies.",
                        "Books", "29.99", "book-agile"),
                p(9, "Ceramic Coffee Mug", "350 ml dishwasher-safe ceramic mug with a matte finish.",
                        "Home", "12.50", "mug"),
                p(10, "LED Desk Lamp", "Dimmable LED lamp with three colour temperatures and USB charging port.",
                        "Home", "33.33", "lamp"),
                p(11, "Desk Organizer", "Bamboo desk organizer with five compartments and a phone stand.",
                        "Home", "50.01", "organizer"),
                p(12, "Yoga Mat", "6 mm non-slip yoga mat with carrying strap.",
                        "Sports", "50.00", "yoga-mat"),
                p(13, "Stainless Water Bottle", "750 ml insulated bottle that keeps drinks cold for 24 hours.",
                        "Sports", "18.75", "bottle"),
                p(14, "Cotton T-Shirt", "Classic crew-neck T-shirt made from 100% organic cotton.",
                        "Clothing", "15.00", "tshirt"));
    }

    private static Product p(long id, String name, String description, String category, String price, String image) {
        return new Product(id, name, description, category, new BigDecimal(price), "/img/products/" + image + ".svg");
    }
}
