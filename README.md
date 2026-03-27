# Endpoint Tester

Script en Python para leer un archivo Excel y ejecutar endpoints HTTP automáticamente. Cada fila del Excel contiene la URL, método HTTP, body y headers necesarios para ejecutar los endpoints.

## Características

- ✅ Lee archivos Excel (.xlsx) con endpoints
- ✅ Soporta múltiples métodos HTTP (GET, POST, PUT, DELETE, PATCH)
- ✅ Manejo de JSON en el body de las peticiones
- ✅ **Autenticación Bearer Token** (global y por fila)
- ✅ **Autenticación API Key** (global y por fila)
- ✅ Headers personalizables
- ✅ Logging detallado de resultados
- ✅ Guarda resultados en Excel
- ✅ Manejo de errores y timeouts
- ✅ Delay configurable entre peticiones
- ✅ Resumen estadístico de resultados

## Instalación

1. Instalar las dependencias:
```bash
pip install -r requirements.txt
```

## Estructura del archivo Excel

El archivo Excel debe contener las siguientes columnas:

| Columna | Requerida | Descripción | Ejemplo |
|---------|-----------|-------------|---------|
| URL | ✅ | URL del endpoint | `https://api.example.com/users` |
| Method | ❌ | Método HTTP (default: POST) | `GET`, `POST`, `PUT`, `DELETE` |
| Body | ✅ | JSON del body (vacío para GET) | `{"name": "John", "age": 30}` |
| Bearer_Token | ❌ | Token Bearer específico para esta fila | `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...` |
| API_Key | ❌ | API Key específica para esta fila | `sk-1234567890abcdef` |
| Headers | ❌ | Headers adicionales en JSON | `{"X-Client-Version": "1.0.0"}` |
| Description | ❌ | Descripción del endpoint | `Crear nuevo usuario` |

### Ejemplo de archivo Excel:

| URL | Method | Body | Bearer_Token | API_Key | Headers | Description |
|-----|--------|------|--------------|---------|---------|-------------|
| https://jsonplaceholder.typicode.com/posts | POST | {"title": "Test", "body": "Content", "userId": 1} | | | | Crear post |
| https://jsonplaceholder.typicode.com/users | GET | | | | | Obtener usuarios |
| https://api.example.com/auth | POST | {"username": "user", "password": "pass"} | | | {"Content-Type": "application/json"} | Autenticación |
| https://api.example.com/users | POST | {"name": "John", "email": "john@example.com"} | eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9... | sk-1234567890abcdef | {"X-Client-Version": "1.0.0"} | Crear usuario con auth |

## Uso

### Uso básico:
```bash
python endpoint_tester.py endpoints.xlsx
```

### Uso avanzado:
```bash
python endpoint_tester.py endpoints.xlsx --timeout 60 --delay 2 --output resultados.xlsx --bearer-token "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." --api-key "sk-1234567890abcdef"
```

### Parámetros disponibles:

- `excel_file`: Ruta al archivo Excel (requerido, excepto con --show-stats)
- `--timeout`: Timeout para las peticiones en segundos (default: 30)
- `--delay`: Delay entre peticiones en segundos (default: 0)
- `--output`: Archivo de salida para los resultados (default: endpoint_test_history.xlsx)
- `--bearer-token`: Bearer token global para todos los endpoints
- `--api-key`: API Key global para todos los endpoints
- `--show-stats`: Mostrar solo estadísticas históricas sin ejecutar tests

## Ejemplos

### 1. Crear archivo Excel de ejemplo:
```bash
python setup_and_test.py
```

### 2. Ejecutar tests con delay:
```bash
python endpoint_tester.py endpoints_example.xlsx --delay 1
```

### 3. Ejecutar con timeout personalizado:
```bash
python endpoint_tester.py endpoints_example.xlsx --timeout 60
```

### 4. Ejecutar con autenticación global:
```bash
python endpoint_tester.py endpoints_example.xlsx --bearer-token "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.global-token" --api-key "sk-global-api-key-1234567890"
```

### 5. Ejecutar con autenticación mixta (global + específica por fila):
```bash
python endpoint_tester.py endpoints_example.xlsx --bearer-token "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.global-token"
```

### 6. Ver solo estadísticas históricas:
```bash
python endpoint_tester.py --show-stats
```

### 7. Ver estadísticas de un archivo específico:
```bash
python endpoint_tester.py --show-stats --output mi_archivo_historico.xlsx
```

## Resultados

El script genera:

1. **Log en consola**: Muestra el progreso en tiempo real
2. **Archivo de log**: `endpoint_test_results.log` con detalles completos
3. **Archivo Excel histórico**: `endpoint_test_history.xlsx` con todos los resultados acumulados

### Estructura del archivo histórico:

| Columna | Descripción |
|---------|-------------|
| row_number | Número de fila del Excel original |
| url | URL del endpoint |
| method | Método HTTP usado |
| status_code | Código de respuesta HTTP |
| response_time | Tiempo de respuesta en segundos |
| response_body | Body de la respuesta |
| error | Error si ocurrió alguno |
| timestamp | Fecha y hora de la ejecución |
| **execution_date** | **Fecha y hora de cuando se ejecutó el script** |

### Características del archivo histórico:

- ✅ **Acumulativo**: Cada ejecución se agrega al mismo archivo
- ✅ **Trazabilidad**: Cada resultado incluye la fecha de ejecución
- ✅ **Estadísticas**: Muestra resumen de todas las ejecuciones históricas
- ✅ **Análisis**: Permite ver tendencias y patrones a lo largo del tiempo

## Logging

El script genera logs detallados que incluyen:

- ✅ Peticiones exitosas con status code y tiempo de respuesta
- ❌ Errores de conexión, timeout, o respuestas HTTP
- 📊 Resumen estadístico al final
- 📝 Log completo en archivo `endpoint_test_results.log`

## Manejo de errores

El script maneja automáticamente:

- **Timeouts**: Peticiones que exceden el tiempo límite
- **Errores de conexión**: URLs no disponibles
- **JSON inválido**: Bodies malformados
- **Archivos Excel**: Formato incorrecto o columnas faltantes
- **URLs vacías**: Filas con datos incompletos

## Casos de uso

- **Testing de APIs**: Validar endpoints de desarrollo
- **Monitoreo**: Verificar disponibilidad de servicios
- **Migración de datos**: Ejecutar múltiples endpoints de forma secuencial
- **Load testing básico**: Ejecutar endpoints con delay configurable
- **Validación de integración**: Probar flujos completos de APIs

## Dependencias

- `pandas`: Para leer archivos Excel
- `requests`: Para ejecutar peticiones HTTP
- `openpyxl`: Para manejar archivos .xlsx
- `xlrd`: Para compatibilidad con archivos Excel antiguos

## Autenticación

El script soporta dos tipos de autenticación:

### 1. Autenticación Global
Puedes especificar un Bearer token y/o API Key que se aplicará a todos los endpoints:

```bash
python endpoint_tester.py endpoints.xlsx --bearer-token "tu-token-aqui" --api-key "tu-api-key-aqui"
```

### 2. Autenticación por Fila
Puedes especificar tokens diferentes para cada endpoint en el Excel usando las columnas `Bearer_Token` y `API_Key`.

### 3. Autenticación Mixta
Puedes combinar ambos métodos. Los tokens específicos de fila tienen prioridad sobre los globales.

### Headers de Autenticación Generados:
- **Bearer Token**: `Authorization: Bearer {token}`
- **API Key**: `x-api-key: {api-key}`

## Notas importantes

1. **Headers por defecto**: Se incluyen automáticamente `Content-Type: application/json` y `Accept: application/json`
2. **Método por defecto**: Si no se especifica, se usa `POST`
3. **Body vacío**: Para peticiones GET, el body puede estar vacío
4. **Timeouts**: Configura un timeout apropiado para evitar bloqueos
5. **Rate limiting**: Usa el parámetro `--delay` para evitar sobrecargar el servidor
6. **Prioridad de autenticación**: Los tokens específicos de fila tienen prioridad sobre los globales
7. **Tokens vacíos**: Si un token está vacío o es "nan", se omite ese header de autenticación

## Troubleshooting

### Error: "Columnas requeridas faltantes"
- Verifica que tu Excel tenga las columnas `URL` y `Body`
- Los nombres de las columnas son case-sensitive

### Error: "Archivo no encontrado"
- Verifica la ruta del archivo Excel
- Usa rutas absolutas si es necesario

### Error: "Timeout"
- Aumenta el valor de `--timeout`
- Verifica que las URLs sean accesibles

### Error: "JSON inválido"
- Verifica que el body esté en formato JSON válido
- Usa comillas dobles en lugar de simples
- Escapa caracteres especiales correctamente

### Error: "401 Unauthorized" o "403 Forbidden"
- Verifica que el Bearer token sea válido y no haya expirado
- Confirma que la API Key sea correcta
- Revisa que los headers de autenticación se estén enviando correctamente
- Usa el logging debug para ver qué headers se están enviando

### Error: "Bearer token no se está aplicando"
- Verifica que la columna `Bearer_Token` esté en el Excel
- Confirma que el token no esté vacío o sea "nan"
- Si usas autenticación global, verifica el parámetro `--bearer-token`

---

## ado_qa_app — Test Cases desde User Stories (Azure DevOps)

Herramienta CLI para **todas** las User Stories de un **sprint** y **equipo** en un proyecto de Azure DevOps: los casos se arman a partir del **título**, **descripción** y **criterios de aceptación** de cada historia; el script crea los work items **Test Case** en ADO y los vincula con **Tested By**.

### Modo recomendado: Cursor (sin API OpenAI en el script)

Por defecto `llm.provider: **cursor**`. El comando `generate` **no** llama a OpenAI: genera **`cursor_test_prompts.md`** (instrucciones + texto de cada US) y una plantilla **`drafts.json`** con `test_cases` vacíos. Abrí el `.md` en **Cursor**, usá **Chat o Agent** para producir el JSON completo, guardalo como `drafts.json` y ejecutá **`apply`**.

### Modo opcional: OpenAI / Azure OpenAI

Si ponés `llm.provider: openai` o `azure_openai` y la API key correspondiente, `generate` y `run` llaman al modelo desde Python (instalá `openai` con pip).

### Requisitos

- Python 3.10+
- PAT de Azure DevOps con permisos de lectura/escritura sobre work items
- Para modo **cursor**: ninguna clave de OpenAI en el script
- Para modo **openai** / **azure_openai**: variables o YAML según abajo

### Configuración

**Variables de entorno (CI o local):**

- `ADO_ORG`, `ADO_PAT` — obligatorios para ADO
- `LLM_PROVIDER=cursor` (por defecto en YAML de ejemplo) u `openai` / `azure_openai`
- Solo si usás API: `OPENAI_API_KEY`, `OPENAI_MODEL`, o variables de Azure OpenAI según `config.example.yaml`

**Archivo YAML:** copiá `config.example.yaml` a `config.local.yaml`; el entorno tiene prioridad.

### Instalación de dependencias

```bash
pip install -r requirements.txt
```

(o solo `pip install -r ado_qa_app/requirements.txt`)

### Comandos

```bash
# Ver User Stories del sprint (no usa IA)
python -m ado_qa_app list-stories --project NombreProyecto --team NombreEquipo --sprint 20 --config config.local.yaml

# Modo Cursor: genera .md para el Agent + plantilla drafts.json (completar en Cursor y guardar)
python -m ado_qa_app generate --project ... --team ... --sprint 20 --config config.local.yaml
# Luego: abrir cursor_test_prompts.md, pedir al Agent el JSON, guardar como drafts.json

# Subir Test Cases a ADO desde drafts.json
python -m ado_qa_app apply -i drafts.json --config config.local.yaml

# Modo OpenAI (llm.provider openai): un solo paso generar+crear
python -m ado_qa_app run --project ... --team ... --sprint 20 --config config.local.yaml

# Con cursor, `run` no aplica: usá generate → Cursor → apply
```

Opcionales:

- `--iteration-path` — si el número de sprint es ambiguo, path completo de la iteración
- `--story-ids 1,2,3` — solo esas historias (`generate` y `run`)
- `--force` en `apply` / `run` — crear aunque ya exista un Test Case con el mismo título vinculado

### Criterios de aceptación (verificación)

1. En ADO aparecen nuevos ítems tipo **Test Case**.
2. En cada User Story, en relaciones, figuran como **Tested By**.
3. El contenido de los pasos refleja la descripción y criterios de la US (revisión de muestreo).

### Desde Cursor

Abrí el repo, terminal integrada, configurá env o `--config`, y ejecutá los comandos anteriores.
