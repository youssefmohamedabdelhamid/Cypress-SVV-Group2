package edu.svv.minishop.web;

import edu.svv.minishop.service.ProductService;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestParam;

/** Product catalog pages (CAT-01..CAT-04). */
@Controller
public class CatalogController {

    private final ProductService productService;

    public CatalogController(ProductService productService) {
        this.productService = productService;
    }

    @GetMapping("/")
    public String catalog(@RequestParam(name = "q", defaultValue = "") String query,
                          @RequestParam(name = "category", defaultValue = "All") String category,
                          Model model) {
        model.addAttribute("products", productService.search(query, category));
        model.addAttribute("categories", productService.categories());
        model.addAttribute("q", query);
        model.addAttribute("category", category);
        return "catalog";
    }

    @GetMapping("/products/{id}")
    public String product(@PathVariable Long id, Model model) {
        model.addAttribute("product", productService.get(id));
        return "product";
    }
}
