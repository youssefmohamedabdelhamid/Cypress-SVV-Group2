package edu.svv.minishop.api;

import edu.svv.minishop.model.Product;
import edu.svv.minishop.service.ProductService;
import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/products")
public class ProductApiController {

    private final ProductService productService;

    public ProductApiController(ProductService productService) {
        this.productService = productService;
    }

    @GetMapping
    public List<Product> list(@RequestParam(name = "q", defaultValue = "") String query,
                              @RequestParam(name = "category", defaultValue = "All") String category) {
        return productService.search(query, category);
    }

    @GetMapping("/{id}")
    public Product get(@PathVariable Long id) {
        return productService.get(id);
    }

    @GetMapping("/categories")
    public List<String> categories() {
        return productService.categories();
    }
}
