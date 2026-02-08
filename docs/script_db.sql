CREATE DATABASE IF NOT EXISTS sneaker_store_v2;
USE sneaker_store_v2;

CREATE TABLE IF NOT EXISTS zapatillas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    marca VARCHAR(100) NOT NULL,
    modelo VARCHAR(100) NOT NULL,
    talla VARCHAR(20) NOT NULL,
    color VARCHAR(50) NOT NULL,
    precio DECIMAL(10, 2) NOT NULL,
    stock INT NOT NULL
);

INSERT INTO zapatillas (marca, modelo, talla, color, precio, stock) VALUES
('Nike', 'Air Jordan 1', '42', 'Rojo/Blanco', 170.00, 15),
('Adidas', 'Forum Low', '40', 'Blanco', 110.00, 20);