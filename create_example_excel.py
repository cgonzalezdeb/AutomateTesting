#!/usr/bin/env python3
"""
Script para crear un archivo Excel de ejemplo con endpoints para testing
"""

import pandas as pd
import json

def create_example_excel():
    """Crear un archivo Excel de ejemplo con endpoints"""
    
    # Datos de ejemplo
    data = {
        'URL': [
            'https://jsonplaceholder.typicode.com/posts',
            'https://jsonplaceholder.typicode.com/users',
            'https://httpbin.org/post',
            'https://httpbin.org/get',
            'https://jsonplaceholder.typicode.com/posts/1'
        ],
        'Method': [
            'POST',
            'GET',
            'POST',
            'GET',
            'PUT'
        ],
        'Body': [
            json.dumps({
                "title": "Test Post",
                "body": "This is a test post",
                "userId": 1
            }),
            '',  # GET request no necesita body
            json.dumps({
                "test": "data",
                "number": 123,
                "boolean": True
            }),
            '',  # GET request no necesita body
            json.dumps({
                "id": 1,
                "title": "Updated Post",
                "body": "This post has been updated",
                "userId": 1
            })
        ],
        'Headers': [
            '',  # Usar headers por defecto
            '',  # Usar headers por defecto
            json.dumps({
                "Custom-Header": "test-value"
            }),
            '',  # Usar headers por defecto
            ''   # Usar headers por defecto
        ],
        'Description': [
            'Crear un nuevo post',
            'Obtener lista de usuarios',
            'Enviar datos de prueba a httpbin',
            'Obtener información de la petición',
            'Actualizar un post existente'
        ]
    }
    
    # Crear DataFrame
    df = pd.DataFrame(data)
    
    # Guardar en Excel
    output_file = 'endpoints_example.xlsx'
    df.to_excel(output_file, index=False)
    
    print(f"Archivo Excel de ejemplo creado: {output_file}")
    print("\nEstructura del archivo:")
    print(df.to_string(index=False))
    
    return output_file

if __name__ == "__main__":
    create_example_excel()
