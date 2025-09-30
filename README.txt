# Inventory Management System

## Description
My project is an Inventory Management System designed to manage products, suppliers, customers, categories, orders, and purchases efficiently. It allows tracking stock levels, order processing, and supplier purchases, providing a clear overview of inventory status.

## Database Tables
- **Categories**: Stores product categories with `category_id`, `category_name`, and `description`.
- **Products**: Stores product details including `product_id`, `product_name`, `description`, `price`, `reorder_level`, `quantity_in_stock`, and foreign keys `category_id` & `supplier_id`.
- **Suppliers**: Contains supplier details like `supplier_id`, `supplier_name`, `phone`, `email`, and `address`.
- **Customers**: Contains customer details such as `customer_id`, `customer_name`, `phone`, `email`, and `address`.
- **Orders**: Tracks customer orders with `order_id`, `order_date`, `customer_id`, and `status`.
- **Orders_Products**: A junction table linking orders and products with `id`, `order_id`, `product_id`, `quantity`, `discount`, and `price`.
- **Purchases**: Records purchases from suppliers with `purchase_id`, `supplier_id`, `purchase_date`, and `total_amount`.
- **Purchases_Products**: A junction table linking purchases and products with `id`, `purchase_id`, `product_id`, `quantity`, and `unit_cost`.

## API Reference

| Endpoint | Method | Parameters | Description |
|----------|--------|------------|-------------|
| /products | GET | None | Get all products |
| /products | POST | None | Add new product |
| /products/ID | GET | ID | Get specific product |
| /products/ID | PUT | ID | Update product |
| /products/ID | DEL | ID | Delete product |
| /categories | GET | None | Get all categories |
| /categories | POST | None | Add new category |
| /categories/ID | GET | ID | Get specific category |
| /categories/ID | PUT | ID | Update category |
| /categories/ID | DEL | ID | Delete category |
| /suppliers | GET | None | Get all suppliers |
| /suppliers | POST | None | Add new supplier |
| /suppliers/ID | GET | ID | Get specific supplier |
| /suppliers/ID | PUT | ID | Update supplier |
| /suppliers/ID | DEL | ID | Delete supplier |
| /orders | GET | None | Get all orders |
| /orders | POST | None | Add new order |
| /orders/ID | GET | ID | Get specific order |
| /orders/ID | PUT | ID | Update order |
| /orders/ID | DEL | ID | Delete order |
| /customers | GET | None | Get all customers |
| /customers | POST | None | Add new customer |
| /customers/ID | GET | ID | Get specific customer |
| /customers/ID | PUT | ID | Update customer |
| /customers/ID | DEL | ID | Delete customer |
| /purchases | GET | None | Get all purchases |
| /purchases | POST | None | Add new purchase |
| /purchases/ID | GET | ID | Get specific purchase |
| /purchases/ID | PUT | ID | Update purchase |
| /purchases/ID | DEL | ID | Delete purchase |

## Retrospective
- **Design Evolution**: Started with basic categories and product tracking, later extended to include customers, orders, suppliers and purchases for complete inventory management.
- **ORM vs Raw SQL**: Chose to use an ORM because it makes working with the database easier by treating tables as Python objects, which improves readability and maintainability.
- **Future Improvements**: Implement role-based access, reporting dashboards, automated low-stock alerts, and RESTful API for integration with external systems.