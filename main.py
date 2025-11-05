import datetime
import os

# --- Constantes para los nombres de archivo ---
# Usar constantes hace que el código sea más fácil de mantener.
ARCHIVO_ENTRADA = "entrada.txt"
ARCHIVO_SALIDA = "salida.txt"
ARCHIVO_LOG_ERRORES = "errores.log"
EDAD_MINIMA = 18

def registrar_error(mensaje_error):
    """
    Registra un mensaje de error detallado en el archivo de log (errores.log).
    Incluye una marca de tiempo para cada error.
    """
    try:
        # 'a' significa 'append' (añadir), para no sobrescribir errores anteriores.
        with open(ARCHIVO_LOG_ERRORES, 'a', encoding='utf-8') as log_file:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_file.write(f"[{timestamp}] - ERROR: {mensaje_error}\n")
    except Exception as e:
        # Si incluso el logging falla, lo mostramos en consola.
        print(f"Error crítico: No se pudo escribir en el archivo de log: {e}")

def crear_archivo_entrada_ejemplo():
    """
    Crea el archivo 'entrada.txt' con datos de ejemplo si no existe.
    Esta función se llama cuando se captura un FileNotFoundError.
    """
    print(f"El archivo '{ARCHIVO_ENTRADA}' no fue encontrado. Creando uno con datos de ejemplo.")
    datos_ejemplo = [
        "Juan,25",
        "Maria,17",
        "Pedro,30",
        "Ana,18",
        "Luis,45",
        "Sofia,22",
        "Carlos,invalido", # Dato inválido para probar el manejo de ValueError
        "Elena,15"
    ]
    try:
        with open(ARCHIVO_ENTRADA, 'w', encoding='utf-8') as f:
            for linea in datos_ejemplo:
                f.write(linea + "\n")
        print(f"Archivo '{ARCHIVO_ENTRADA}' creado exitosamente.")
    except PermissionError:
        # Manejo de excepción si no hay permisos para crear el archivo.
        mensaje = f"Permiso denegado. No se pudo crear el archivo '{ARCHIVO_ENTRADA}'."
        print(mensaje)
        registrar_error(mensaje)
        # Devolvemos una lista vacía porque no se pudo crear ni leer el archivo.
        return []
    except Exception as e:
        mensaje = f"Un error inesperado ocurrió al crear el archivo de ejemplo: {e}"
        print(mensaje)
        registrar_error(mensaje)
        return []


def leer_archivo_entrada():
    """
    Lee las líneas del archivo de entrada.
    Devuelve una lista de líneas leídas.
    """
    try:
        # Usamos 'with' para asegurar que el archivo se cierre automáticamente.
        with open(ARCHIVO_ENTRADA, 'r', encoding='utf-8') as f:
            lineas = f.readlines()
            return lineas
    except FileNotFoundError:
        # Manejo de excepción específica: el archivo no existe.
        # Se procede a crearlo y luego se intenta leer de nuevo.
        crear_archivo_entrada_ejemplo()
        # Hacemos una llamada recursiva para leer el archivo recién creado.
        # Se añade un control para evitar un bucle infinito si la creación falla.
        if os.path.exists(ARCHIVO_ENTRADA):
            return leer_archivo_entrada()
        else:
            return [] # Devuelve lista vacía si la creación falló.
    except PermissionError:
        # Manejo de excepción específica: no hay permisos de lectura.
        mensaje = f"Permiso denegado. No se puede leer el archivo '{ARCHIVO_ENTRADA}'."
        print(mensaje)
        registrar_error(mensaje)
        return []
    except Exception as e:
        # Manejo de excepción genérica para cualquier otro problema de lectura.
        mensaje = f"Error inesperado al leer el archivo '{ARCHIVO_ENTRADA}': {e}"
        print(mensaje)
        registrar_error(mensaje)
        return []

def procesar_datos(lineas):
    """
    Procesa una lista de líneas, filtra por edad y formatea los resultados.
    Devuelve una lista de strings listos para ser escritos en el archivo de salida.
    """
    resultados = []
    for i, linea in enumerate(lineas):
        # Usamos strip() para eliminar espacios en blanco y saltos de línea.
        linea_limpia = linea.strip()
        if not linea_limpia:
            continue # Ignorar líneas vacías

        try:
            # Intentamos desempaquetar el nombre y la edad.
            nombre, edad_str = linea_limpia.split(',')
            
            # Intentamos convertir la edad a un número entero.
            # Este es el punto donde puede ocurrir un ValueError.
            edad = int(edad_str)

            # Filtramos por la edad mínima.
            if edad >= EDAD_MINIMA:
                # Formateamos la línea para el archivo de salida.
                resultado_formateado = f"Nombre: {nombre.strip()}, Edad: {edad}"
                resultados.append(resultado_formateado)

        except ValueError:
            # Manejo de excepción específica: ocurre si la edad no es un número
            # o si la línea no tiene el formato "nombre,edad".
            mensaje = f"Formato de datos inválido en la línea {i+1} del archivo de entrada: '{linea_limpia}'. Se omitirá."
            print(mensaje)
            registrar_error(mensaje)
        except Exception as e:
            # Manejo de excepción genérica para otros problemas inesperados en el procesamiento.
            mensaje = f"Error inesperado procesando la línea {i+1}: '{linea_limpia}'. Error: {e}"
            print(mensaje)
            registrar_error(mensaje)
            
    return resultados

def escribir_archivo_salida(resultados):
    """
    Escribe los resultados procesados en el archivo de salida.
    """
    try:
        with open(ARCHIVO_SALIDA, 'w', encoding='utf-8') as f:
            for linea in resultados:
                f.write(linea + "\n")
        print(f"Resultados guardados exitosamente en '{ARCHIVO_SALIDA}'.")
    except PermissionError:
        # Manejo de excepción específica: no hay permisos de escritura.
        mensaje = f"Permiso denegado. No se pudo escribir en el archivo '{ARCHIVO_SALIDA}'."
        print(mensaje)
        registrar_error(mensaje)
    except Exception as e:
        # Manejo de excepción genérica para cualquier otro problema de escritura.
        mensaje = f"Error inesperado al escribir en el archivo '{ARCHIVO_SALIDA}': {e}"
        print(mensaje)
        registrar_error(mensaje)

def main():
    """
    Función principal que orquesta todo el proceso.
    """
    try:
        print("--- Iniciando el procesamiento de datos ---")
        lineas_leidas = leer_archivo_entrada()
        
        if lineas_leidas: # Solo procesar si se leyó algo
            datos_procesados = procesar_datos(lineas_leidas)
            if datos_procesados: # Solo escribir si hay resultados
                escribir_archivo_salida(datos_procesados)
            else:
                print("No se encontraron personas mayores de 18 años para escribir en el archivo de salida.")
        else:
            print("No se pudo leer ningún dato del archivo de entrada. Proceso detenido.")

    except Exception as e:
        # Una captura final para cualquier error no previsto en las funciones.
        mensaje = f"Ha ocurrido un error fatal en la ejecución principal: {e}"
        print(mensaje)
        registrar_error(mensaje)
    finally:
        # El bloque finally se ejecuta siempre, haya o no errores.
        # Es ideal para mostrar un mensaje de finalización.
        print("--- Proceso finalizado ---")

if __name__ == "__main__":
    main()
