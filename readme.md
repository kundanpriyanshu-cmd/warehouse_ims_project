# Warehouse Inventory Management System (IMS)

A modular Object-Oriented Python IMS built with package separation (`warehouse_core`) and input/state validation.

## Project Structure
- `warehouse_core/location.py`: `Location` class (`has-a` composition with products).
- `warehouse_core/product.py`: Abstract `BaseProduct` class with `_stock` encapsulation, `__eq__` SKU comparison, and subclasses (`TechItem`, `FreshItem`).
- `warehouse_core/security.py`: Input sanitization helpers and environment-based credential lookup (`os.getenv`).
- `main.py`: Driver script demonstrating polymorphism, SKU equality, and dispatch validation.

## How to Run
```bash
python main.py
```