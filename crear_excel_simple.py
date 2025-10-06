import pandas as pd
import json

# Crear datos de ejemplo
data = {
    'URL': [
        'https://httpbin.org/get',
        'https://httpbin.org/post',
        'https://jsonplaceholder.typicode.com/posts'
    ],
    'Method': [
        'GET',
        'POST', 
        'POST'
    ],
    'Body': [
        '',  # GET no necesita body
        '{"test": "data", "number": 123}',
        '{"title": "Test Post", "body": "Content", "userId": 1}'
    ],
    'Bearer_Token': [
        '',  # Sin token específico
        'mi-bearer-token-aqui',
        ''   # Sin token específico
    ],
    'API_Key': [
        '',  # Sin API key específica
        'mi-api-key-aqui',
        ''   # Sin API key específica
    ],
    'Headers': [
        '',  # Sin headers adicionales
        '{"X-Custom-Header": "test-value"}',
        ''   # Sin headers adicionales
    ],
    'Description': [
        'Test GET request',
        'Test POST con autenticación',
        'Crear post en JSONPlaceholder'
    ]
}

# Crear DataFrame y guardar
df = pd.DataFrame(data)
df.to_excel('mi_endpoints.xlsx', index=False)

print("Archivo Excel creado: mi_endpoints.xlsx")
print("\nContenido del archivo:")
print(df.to_string(index=False))
print("\nAhora puedes ejecutar:")
print("py endpoint_tester.py mi_endpoints.xlsx")
