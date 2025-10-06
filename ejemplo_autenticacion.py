#!/usr/bin/env python3
"""
Ejemplo de uso del Endpoint Tester con autenticación Bearer Token y API Key
"""

import pandas as pd
import json
from endpoint_tester import EndpointTester

def crear_ejemplo_con_autenticacion():
    """Crear un archivo Excel de ejemplo que demuestra diferentes tipos de autenticación"""
    
    # Datos de ejemplo con diferentes escenarios de autenticación
    data = {
        'URL': [
            'https://httpbin.org/get',
            'https://httpbin.org/post',
            'https://httpbin.org/headers',
            'https://httpbin.org/bearer',
            'https://httpbin.org/anything'
        ],
        'Method': [
            'GET',
            'POST',
            'GET',
            'GET',
            'POST'
        ],
        'Body': [
            '',  # GET request
            json.dumps({
                "message": "Test POST request",
                "data": {"key": "value"}
            }),
            '',  # GET request
            '',  # GET request
            json.dumps({
                "test": "authentication",
                "timestamp": "2024-01-01T00:00:00Z"
            })
        ],
        'Bearer_Token': [
            '',  # Sin token específico - usará el global
            'token-especifico-para-post',  # Token específico para esta fila
            '',  # Sin token específico - usará el global
            'token-para-bearer-test',  # Token específico para esta fila
            ''   # Sin token específico - usará el global
        ],
        'API_Key': [
            '',  # Sin API key específica - usará la global
            'api-key-especifica-post',  # API key específica para esta fila
            'api-key-especifica-headers',  # API key específica para esta fila
            '',  # Sin API key específica - usará la global
            ''   # Sin API key específica - usará la global
        ],
        'Headers': [
            '',  # Sin headers adicionales
            json.dumps({
                "X-Custom-Header": "POST-specific"
            }),
            json.dumps({
                "X-Request-ID": "headers-test-123"
            }),
            '',  # Sin headers adicionales
            json.dumps({
                "X-Client-Version": "1.0.0",
                "X-Request-Source": "automation"
            })
        ],
        'Description': [
            'GET request con autenticación global',
            'POST request con autenticación específica (Bearer + API Key)',
            'GET request con API Key específica',
            'GET request con Bearer token específico',
            'POST request con autenticación global + headers adicionales'
        ]
    }
    
    # Crear DataFrame
    df = pd.DataFrame(data)
    
    # Guardar en Excel
    output_file = 'ejemplo_autenticacion.xlsx'
    df.to_excel(output_file, index=False)
    
    print(f"Archivo Excel de ejemplo con autenticación creado: {output_file}")
    print("\nEstructura del archivo:")
    print(df.to_string(index=False))
    
    return output_file

def probar_autenticacion():
    """Probar el endpoint tester con diferentes configuraciones de autenticación"""
    
    print("\n" + "="*60)
    print("PROBANDO DIFERENTES CONFIGURACIONES DE AUTENTICACIÓN")
    print("="*60)
    
    # Crear archivo de ejemplo
    excel_file = crear_ejemplo_con_autenticacion()
    
    # Configuración 1: Solo autenticación global
    print("\n1. Probando con autenticación GLOBAL únicamente:")
    print("-" * 50)
    tester1 = EndpointTester(
        excel_file, 
        timeout=10,
        bearer_token='global-bearer-token-12345',
        api_key='global-api-key-67890'
    )
    tester1.run_tests(delay_between_requests=0.5)
    tester1.print_summary()
    
    # Configuración 2: Sin autenticación global (solo específica por fila)
    print("\n2. Probando con autenticación ESPECÍFICA por fila:")
    print("-" * 50)
    tester2 = EndpointTester(excel_file, timeout=10)
    tester2.run_tests(delay_between_requests=0.5)
    tester2.print_summary()
    
    # Configuración 3: Autenticación mixta (global + específica)
    print("\n3. Probando con autenticación MIXTA (global + específica):")
    print("-" * 50)
    tester3 = EndpointTester(
        excel_file, 
        timeout=10,
        bearer_token='global-bearer-token-mixto',
        api_key='global-api-key-mixto'
    )
    tester3.run_tests(delay_between_requests=0.5)
    tester3.print_summary()
    
    print(f"\nTodos los resultados se han guardado en archivos separados.")
    print("Revisa los logs para ver los headers de autenticación enviados.")

if __name__ == "__main__":
    probar_autenticacion()
