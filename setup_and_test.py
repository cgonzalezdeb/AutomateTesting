#!/usr/bin/env python3
"""
Script para configurar el entorno y crear archivos de ejemplo
"""

import pandas as pd
import json
import os

def create_example_excel():
    """Crear un archivo Excel de ejemplo con endpoints"""
    
    # Datos de ejemplo
    data = {
        'URL': [
            'https://jsonplaceholder.typicode.com/posts',
            'https://jsonplaceholder.typicode.com/users',
            'https://httpbin.org/post',
            'https://httpbin.org/get',
            'https://jsonplaceholder.typicode.com/posts/1',
            'https://api.example.com/users',
            'https://api.example.com/orders'
        ],
        'Method': [
            'POST',
            'GET',
            'POST',
            'GET',
            'PUT',
            'POST',
            'GET'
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
            }),
            json.dumps({
                "name": "John Doe",
                "email": "john@example.com",
                "age": 30
            }),
            ''  # GET request no necesita body
        ],
        'Bearer_Token': [
            '',  # Sin token específico
            '',  # Sin token específico
            '',  # Sin token específico
            '',  # Sin token específico
            '',  # Sin token específico
            'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...',  # Token específico para este endpoint
            ''   # Sin token específico
        ],
        'API_Key': [
            '',  # Sin API key específica
            '',  # Sin API key específica
            '',  # Sin API key específica
            '',  # Sin API key específica
            '',  # Sin API key específica
            'sk-1234567890abcdef',  # API key específica para este endpoint
            ''   # Sin API key específica
        ],
        'Headers': [
            '',  # Usar headers por defecto
            '',  # Usar headers por defecto
            json.dumps({
                "Custom-Header": "test-value"
            }),
            '',  # Usar headers por defecto
            '',  # Usar headers por defecto
            json.dumps({
                "X-Client-Version": "1.0.0"
            }),
            ''   # Usar headers por defecto
        ],
        'Description': [
            'Crear un nuevo post (sin autenticación)',
            'Obtener lista de usuarios (sin autenticación)',
            'Enviar datos de prueba a httpbin (sin autenticación)',
            'Obtener información de la petición (sin autenticación)',
            'Actualizar un post existente (sin autenticación)',
            'Crear usuario con autenticación Bearer + API Key',
            'Obtener órdenes con autenticación global'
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

def test_endpoint_tester():
    """Probar el endpoint tester con el archivo de ejemplo"""
    try:
        from endpoint_tester import EndpointTester
        
        print("\n" + "="*50)
        print("PROBANDO ENDPOINT TESTER")
        print("="*50)
        
        # Crear tester con autenticación global de ejemplo
        tester = EndpointTester(
            'endpoints_example.xlsx', 
            timeout=10,
            bearer_token='eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.global-token',  # Token global
            api_key='sk-global-api-key-1234567890'  # API Key global
        )
        
        # Ejecutar tests
        tester.run_tests(delay_between_requests=1)
        
        # Guardar resultados
        output_file = tester.save_results()
        
        # Mostrar resumen
        tester.print_summary()
        
        print(f"\nProceso completado. Resultados guardados en: {output_file}")
        
    except Exception as e:
        print(f"Error durante la prueba: {str(e)}")

if __name__ == "__main__":
    print("Configurando entorno de testing...")
    
    # Crear archivo Excel de ejemplo
    excel_file = create_example_excel()
    
    # Probar el endpoint tester
    test_endpoint_tester()
