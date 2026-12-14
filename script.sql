-- Script de base de datos: Evaluación Unidad II (PostgreSQL)
-- Ejecutar sobre la base creada en Layerbase.
-- Si tu proveedor ya te da la base creada, omite las dos primeras líneas.

-- CREATE DATABASE examen_db;
-- \c examen_db

DROP TABLE IF EXISTS usuarios;

CREATE TABLE usuarios (
    id            SERIAL PRIMARY KEY,
    username      VARCHAR(50)  NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL
);

-- Contraseñas guardadas con PBKDF2-SHA256 (nunca en texto plano)
-- admin / Admin123*     |     erick / Prueba456*
INSERT INTO usuarios (username, password_hash) VALUES
    ('admin', 'pbkdf2$120000$375e067bc10fe0de$95a99fbd0df8f367b3447c6f641b1d0e3472f1f4162ae9fe832184f2980971aa'),
    ('erick', 'pbkdf2$120000$dde210e434e4cecd$8bcb52b469fd96ed110a938d5585b3dd81fb438f39363aaf6fc38d7895ea271f');
