#!/usr/bin/env python3
"""
Script para leer un archivo Excel y ejecutar endpoints HTTP
Cada fila del Excel debe contener: URL, Body (JSON), y opcionalmente Method
"""

import pandas as pd
import requests
import json
import logging
import sys
from typing import Dict, Any, Optional
import argparse
from datetime import datetime
import time

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('endpoint_test_results.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class EndpointTester:
    def __init__(self, excel_file: str, timeout: int = 30, bearer_token: str = None, api_key: str = None):
        """
        Inicializar el tester de endpoints
        
        Args:
            excel_file: Ruta al archivo Excel
            timeout: Timeout para las peticiones HTTP en segundos
            bearer_token: Token de autorización Bearer (opcional)
            api_key: API Key para header x-api-key (opcional)
        """
        self.excel_file = excel_file
        self.timeout = timeout
        self.bearer_token = bearer_token
        self.api_key = api_key
        self.results = []
        
    def read_excel_data(self) -> pd.DataFrame:
        """
        Leer datos del archivo Excel
        
        Returns:
            DataFrame con los datos del Excel
        """
        try:
            # Leer el archivo Excel
            df = pd.read_excel(self.excel_file)
            logger.info(f"Archivo Excel leído exitosamente. {len(df)} filas encontradas.")
            
            # Validar columnas requeridas
            required_columns = ['URL', 'Body']
            missing_columns = [col for col in required_columns if col not in df.columns]
            
            if missing_columns:
                raise ValueError(f"Columnas requeridas faltantes: {missing_columns}")
            
            # Agregar columnas opcionales si no existen
            if 'Method' not in df.columns:
                df['Method'] = 'POST'  # Default method
                logger.info("Columna 'Method' no encontrada. Usando 'POST' como default.")
            
            if 'Bearer_Token' not in df.columns:
                df['Bearer_Token'] = ''  # Default empty
                logger.info("Columna 'Bearer_Token' no encontrada. Usando token global o vacío.")
            
            if 'API_Key' not in df.columns:
                df['API_Key'] = ''  # Default empty
                logger.info("Columna 'API_Key' no encontrada. Usando API key global o vacío.")
            
            return df
            
        except FileNotFoundError:
            logger.error(f"Archivo no encontrado: {self.excel_file}")
            raise
        except Exception as e:
            logger.error(f"Error al leer el archivo Excel: {str(e)}")
            raise
    
    def parse_body(self, body_str: str) -> Dict[str, Any]:
        """
        Parsear el body JSON desde string
        
        Args:
            body_str: String que contiene el JSON
            
        Returns:
            Diccionario con el body parseado
        """
        try:
            if pd.isna(body_str) or body_str == '':
                return {}
            
            # Si ya es un diccionario, devolverlo
            if isinstance(body_str, dict):
                return body_str
            
            # Parsear como JSON
            return json.loads(body_str)
            
        except json.JSONDecodeError as e:
            logger.warning(f"Error al parsear JSON: {str(e)}. Usando string vacío.")
            return {}
        except Exception as e:
            logger.warning(f"Error inesperado al parsear body: {str(e)}")
            return {}
    
    def execute_endpoint(self, url: str, method: str, body: Dict[str, Any], 
                        headers: Optional[Dict[str, str]] = None, 
                        bearer_token: Optional[str] = None, 
                        api_key: Optional[str] = None) -> Dict[str, Any]:
        """
        Ejecutar un endpoint HTTP
        
        Args:
            url: URL del endpoint
            method: Método HTTP (GET, POST, PUT, DELETE, etc.)
            body: Body de la petición
            headers: Headers adicionales
            bearer_token: Token Bearer para autorización
            api_key: API Key para header x-api-key
            
        Returns:
            Diccionario con el resultado de la petición
        """
        result = {
            'url': url,
            'method': method,
            'status_code': None,
            'response_time': None,
            'response_body': None,
            'error': None,
            'timestamp': datetime.now().isoformat()
        }
        
        try:
            # Headers por defecto
            default_headers = {
                'Content-Type': 'application/json',
                'Accept': 'application/json'
            }
            
            # Agregar Bearer token si está disponible
            token_to_use = bearer_token or self.bearer_token
            if token_to_use and token_to_use.strip():
                default_headers['Authorization'] = f'Bearer {token_to_use.strip()}'
                logger.debug(f"Agregando Bearer token para {url}")
            
            # Agregar API Key si está disponible
            key_to_use = api_key or self.api_key
            if key_to_use and key_to_use.strip():
                default_headers['x-api-key'] = key_to_use.strip()
                logger.debug(f"Agregando API Key para {url}")
            
            if headers:
                default_headers.update(headers)
            
            # Ejecutar la petición
            start_time = time.time()
            
            if method.upper() == 'GET':
                response = requests.get(url, headers=default_headers, timeout=self.timeout)
            elif method.upper() == 'POST':
                response = requests.post(url, json=body, headers=default_headers, timeout=self.timeout)
            elif method.upper() == 'PUT':
                response = requests.put(url, json=body, headers=default_headers, timeout=self.timeout)
            elif method.upper() == 'DELETE':
                response = requests.delete(url, headers=default_headers, timeout=self.timeout)
            elif method.upper() == 'PATCH':
                response = requests.patch(url, json=body, headers=default_headers, timeout=self.timeout)
            else:
                raise ValueError(f"Método HTTP no soportado: {method}")
            
            end_time = time.time()
            
            # Guardar resultados
            result['status_code'] = response.status_code
            result['response_time'] = round(end_time - start_time, 3)
            
            try:
                result['response_body'] = response.json()
            except:
                result['response_body'] = response.text
            
            logger.info(f"✓ {method} {url} - Status: {response.status_code} - Time: {result['response_time']}s")
            
        except requests.exceptions.Timeout:
            result['error'] = f"Timeout después de {self.timeout} segundos"
            logger.error(f"✗ {method} {url} - Timeout")
            
        except requests.exceptions.ConnectionError:
            result['error'] = "Error de conexión"
            logger.error(f"✗ {method} {url} - Error de conexión")
            
        except requests.exceptions.RequestException as e:
            result['error'] = str(e)
            logger.error(f"✗ {method} {url} - Error: {str(e)}")
            
        except Exception as e:
            result['error'] = f"Error inesperado: {str(e)}"
            logger.error(f"✗ {method} {url} - Error inesperado: {str(e)}")
        
        return result
    
    def run_tests(self, delay_between_requests: float = 0) -> None:
        """
        Ejecutar todos los tests desde el archivo Excel
        
        Args:
            delay_between_requests: Delay en segundos entre peticiones
        """
        try:
            # Leer datos del Excel
            df = self.read_excel_data()
            
            logger.info(f"Iniciando ejecución de {len(df)} endpoints...")
            
            for index, row in df.iterrows():
                try:
                    # Extraer datos de la fila
                    url = str(row['URL']).strip()
                    method = str(row['Method']).strip().upper()
                    body = self.parse_body(row['Body'])
                    
                    # Bearer token específico de la fila
                    bearer_token = None
                    if 'Bearer_Token' in row and pd.notna(row['Bearer_Token']):
                        bearer_token = str(row['Bearer_Token']).strip()
                    
                    # API Key específica de la fila
                    api_key = None
                    if 'API_Key' in row and pd.notna(row['API_Key']):
                        api_key = str(row['API_Key']).strip()
                    
                    # Headers opcionales
                    headers = None
                    if 'Headers' in row and pd.notna(row['Headers']):
                        try:
                            headers = json.loads(str(row['Headers']))
                        except:
                            logger.warning(f"Fila {index + 1}: No se pudieron parsear los headers")
                    
                    # Validar URL
                    if not url or url == 'nan':
                        logger.warning(f"Fila {index + 1}: URL vacía, saltando...")
                        continue
                    
                    # Ejecutar endpoint
                    result = self.execute_endpoint(url, method, body, headers, bearer_token, api_key)
                    result['row_number'] = index + 1
                    self.results.append(result)
                    
                    # Delay entre peticiones si se especifica
                    if delay_between_requests > 0 and index < len(df) - 1:
                        time.sleep(delay_between_requests)
                        
                except Exception as e:
                    logger.error(f"Error procesando fila {index + 1}: {str(e)}")
                    error_result = {
                        'row_number': index + 1,
                        'url': str(row.get('URL', 'N/A')),
                        'method': str(row.get('Method', 'N/A')),
                        'error': f"Error procesando fila: {str(e)}",
                        'timestamp': datetime.now().isoformat()
                    }
                    self.results.append(error_result)
            
            logger.info(f"Ejecución completada. {len(self.results)} resultados obtenidos.")
            
        except Exception as e:
            logger.error(f"Error durante la ejecución: {str(e)}")
            raise
    
    def save_results(self, output_file: str = None) -> str:
        """
        Guardar resultados en un archivo Excel acumulativo
        
        Args:
            output_file: Nombre del archivo de salida (default: endpoint_test_history.xlsx)
            
        Returns:
            Ruta del archivo guardado
        """
        if not output_file:
            output_file = "endpoint_test_history.xlsx"
        
        try:
            # Agregar fecha de ejecución a todos los resultados
            execution_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            for result in self.results:
                result['execution_date'] = execution_date
            
            # Crear DataFrame con los nuevos resultados
            df_new_results = pd.DataFrame(self.results)
            
            # Intentar leer el archivo existente
            try:
                df_existing = pd.read_excel(output_file)
                logger.info(f"Archivo existente encontrado. Agregando {len(df_new_results)} nuevos resultados.")
                
                # Combinar resultados existentes con los nuevos
                df_combined = pd.concat([df_existing, df_new_results], ignore_index=True)
                
            except FileNotFoundError:
                logger.info(f"Archivo no existe. Creando nuevo archivo con {len(df_new_results)} resultados.")
                df_combined = df_new_results
            
            # Guardar el archivo combinado
            df_combined.to_excel(output_file, index=False)
            
            # Mostrar estadísticas del archivo
            total_executions = len(df_combined)
            unique_dates = df_combined['execution_date'].nunique()
            logger.info(f"Resultados guardados en: {output_file}")
            logger.info(f"Total de ejecuciones en el archivo: {total_executions}")
            logger.info(f"Total de fechas únicas: {unique_dates}")
            
            return output_file
            
        except Exception as e:
            logger.error(f"Error al guardar resultados: {str(e)}")
            raise
    
    def print_summary(self) -> None:
        """
        Imprimir resumen de los resultados
        """
        if not self.results:
            logger.info("No hay resultados para mostrar.")
            return
        
        total = len(self.results)
        successful = len([r for r in self.results if r.get('status_code') and 200 <= r['status_code'] < 300])
        failed = total - successful
        
        logger.info("\n" + "="*50)
        logger.info("RESUMEN DE RESULTADOS - EJECUCION ACTUAL")
        logger.info("="*50)
        logger.info(f"Total de endpoints: {total}")
        logger.info(f"Exitosos (2xx): {successful}")
        logger.info(f"Fallidos: {failed}")
        logger.info(f"Tasa de éxito: {(successful/total)*100:.1f}%")
        
        if failed > 0:
            logger.info("\nEndpoints fallidos:")
            for result in self.results:
                if not (result.get('status_code') and 200 <= result['status_code'] < 300):
                    logger.info(f"  - Fila {result.get('row_number', 'N/A')}: {result.get('url', 'N/A')} - {result.get('error', 'Status: ' + str(result.get('status_code', 'N/A')))}")
    
    def show_history_stats(self, history_file: str = "endpoint_test_history.xlsx") -> None:
        """
        Mostrar estadísticas del archivo histórico
        
        Args:
            history_file: Ruta al archivo histórico
        """
        try:
            df_history = pd.read_excel(history_file)
            
            logger.info("\n" + "="*50)
            logger.info("ESTADISTICAS DEL ARCHIVO HISTORICO")
            logger.info("="*50)
            
            # Estadísticas generales
            total_executions = len(df_history)
            unique_dates = df_history['execution_date'].nunique()
            unique_urls = df_history['url'].nunique()
            
            logger.info(f"Total de ejecuciones históricas: {total_executions}")
            logger.info(f"Fechas únicas de ejecución: {unique_dates}")
            logger.info(f"URLs únicas probadas: {unique_urls}")
            
            # Estadísticas por fecha
            if 'execution_date' in df_history.columns:
                logger.info("\nEjecuciones por fecha:")
                date_counts = df_history['execution_date'].value_counts().sort_index()
                for date, count in date_counts.items():
                    logger.info(f"  {date}: {count} endpoints")
            
            # Estadísticas de éxito
            if 'status_code' in df_history.columns:
                successful = len(df_history[df_history['status_code'].between(200, 299)])
                failed = total_executions - successful
                success_rate = (successful / total_executions) * 100 if total_executions > 0 else 0
                
                logger.info(f"\nEstadísticas de éxito históricas:")
                logger.info(f"  Exitosos: {successful}")
                logger.info(f"  Fallidos: {failed}")
                logger.info(f"  Tasa de éxito: {success_rate:.1f}%")
            
            # URLs más probadas
            if 'url' in df_history.columns:
                logger.info(f"\nURLs más probadas:")
                url_counts = df_history['url'].value_counts().head(5)
                for url, count in url_counts.items():
                    logger.info(f"  {url}: {count} veces")
                    
        except FileNotFoundError:
            logger.info(f"Archivo histórico no encontrado: {history_file}")
        except Exception as e:
            logger.error(f"Error al leer estadísticas históricas: {str(e)}")

def main():
    parser = argparse.ArgumentParser(description='Ejecutar endpoints desde un archivo Excel')
    parser.add_argument('excel_file', nargs='?', help='Ruta al archivo Excel con los endpoints')
    parser.add_argument('--timeout', type=int, default=30, help='Timeout para las peticiones (segundos)')
    parser.add_argument('--delay', type=float, default=0, help='Delay entre peticiones (segundos)')
    parser.add_argument('--output', help='Archivo de salida para los resultados')
    parser.add_argument('--bearer-token', help='Bearer token global para todos los endpoints')
    parser.add_argument('--api-key', help='API Key global para todos los endpoints')
    parser.add_argument('--show-stats', action='store_true', help='Mostrar solo estadísticas históricas sin ejecutar tests')
    
    args = parser.parse_args()
    
    try:
        # Si solo se quieren ver estadísticas
        if args.show_stats:
            tester = EndpointTester("", args.timeout)  # No necesitamos archivo para solo mostrar stats
            tester.show_history_stats(args.output or "endpoint_test_history.xlsx")
            return
        
        # Validar que se proporcione el archivo Excel
        if not args.excel_file:
            logger.error("Se requiere especificar un archivo Excel para ejecutar los tests.")
            sys.exit(1)
        
        # Crear tester
        tester = EndpointTester(args.excel_file, args.timeout, args.bearer_token, args.api_key)
        
        # Ejecutar tests
        tester.run_tests(args.delay)
        
        # Guardar resultados
        output_file = tester.save_results(args.output)
        
        # Mostrar resumen
        tester.print_summary()
        
        # Mostrar estadísticas históricas
        tester.show_history_stats(output_file)
        
        logger.info(f"\nProceso completado. Resultados guardados en: {output_file}")
        
    except Exception as e:
        logger.error(f"Error en la ejecución: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
