package edu.svv.minishop.service;

import edu.svv.minishop.model.Product;
import edu.svv.minishop.repository.ProductRepository;
import java.util.List;
import java.util.Locale;
import org.springframework.stereotype.Service;

/** Catalog browsing: search by name (CAT-02) and filter by category (CAT-03). */
@Service
public class ProductService {

    private final ProductRepository products;

    public ProductService(ProductRepository products) {
        this.products = products;
    }

    /**
     * @param query    case-insensitive part of the product name; blank = no name filter
     * @param category exact category name; blank or "All" = every category
     */
    public List<Product> search(String query, String category) {
        String q = InputRules.trim(query).toLowerCase(Locale.ROOT);
        String c = InputRules.trim(category);
        boolean allCategories = c.isEmpty() || c.equalsIgnoreCase("All");
        return products.findAllByOrderByIdAsc().stream()
                .filter(p -> q.isEmpty() || p.getName().toLowerCase(Locale.ROOT).contains(q))
                .filter(p -> allCategories || p.getCategory().equalsIgnoreCase(c))
                .toList();
    }

    public List<String> categories() {
        return products.findDistinctCategories();
    }

    public Product get(Long id) {
        return products.findById(id).orElseThrow(() -> new NotFoundException("Product " + id + " does not exist."));
    }
}
