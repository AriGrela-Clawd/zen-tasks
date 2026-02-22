#!/usr/bin/env python3
"""Ejemplo básico de uso de la aplicación."""

from src.database import init_db
from src.core import add_item, list_items

def main():
    # Inicializar
    init_db()
    print("Base de datos inicializada")
    
    # Agregar algunos items de ejemplo
    print("\nAgregando items de ejemplo...")
    item1 = add_item("Item de prueba 1", "demo")
    item2 = add_item("Item de prueba 2", "demo")
    print(f"Creados: #{item1}, #{item2}")
    
    # Listar
    print("\nItems en la base de datos:")
    for item in list_items():
        print(f"  #{item[0]}: {item[1]}")

if __name__ == '__main__':
    main()
