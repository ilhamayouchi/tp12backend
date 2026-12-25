package com.example.product;

import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;
import org.springframework.http.*;
import org.springframework.transaction.annotation.Transactional;
import java.util.List;

@RestController
@RequestMapping("/api/products")
public class ProductController {
    private final ProductRepository repo;
    public ProductController(ProductRepository repo) { this.repo = repo; }

    @GetMapping
    public List<Product> getAll() { return repo.findAll(); }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public Product create(@Valid @RequestBody ProductInput input) {
        return repo.save(new Product(input));
    }

    @GetMapping("/{id}")
    public ResponseEntity<Product> get(@PathVariable Integer id) {
        return ResponseEntity.of(repo.findById(id));
    }

    @PutMapping("/{id}")
    @Transactional
    public ResponseEntity<Product> update(@PathVariable Integer id, @Valid @RequestBody ProductInput dto) {
        return ResponseEntity.of(repo.findById(id).map(product -> {
            product.name = dto.name().strip();
            product.price = dto.price();
            return product;
        }));
    }

    @DeleteMapping("/{id}")
    @Transactional
    public ResponseEntity<Void> delete(@PathVariable Integer id) {
        var product = repo.findById(id);
        if (product.isEmpty()) return ResponseEntity.notFound().build();
        repo.delete(product.get());
        return ResponseEntity.noContent().build();
    }
}
