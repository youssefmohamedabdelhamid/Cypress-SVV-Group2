package edu.svv.minishop.repository;

import edu.svv.minishop.model.Product;
import java.util.List;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;

public interface ProductRepository extends JpaRepository<Product, Long> {

    List<Product> findAllByOrderByIdAsc();

    @Query("select distinct p.category from Product p order by p.category")
    List<String> findDistinctCategories();
}
