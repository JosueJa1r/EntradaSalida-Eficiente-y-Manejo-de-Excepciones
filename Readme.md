========================================
  Procesador de Datos de Personas
========================================

**Datos del Alumno**
- **Nombre:** Josué Jair Pelagio Monroy
- **Carrera:** Lic. Ciencia De Datos Para Negocios
- **Grupo:** 202

---

Este programa en Python lee un archivo de texto llamado 'entrada.txt',
procesa los datos para filtrar personas mayores de 18 años y escribe
los resultados en un archivo llamado 'salida.txt'.

------------------------
Instrucciones de Ejecución
------------------------

1. Asegúrate de tener Python 3 instalado.
2. Guarda el archivo 'procesador_datos.py' en una carpeta.
3. Abre una terminal o línea de comandos en esa carpeta.
4. Ejecuta el programa con el siguiente comando:
   python procesador_datos.py

------------------------
Funcionamiento
------------------------

- Caso 1: Funcionamiento Normal
  Si existe un archivo 'entrada.txt' con formato correcto (ej: Ana,25),
  el programa lo leerá, filtrará las líneas y creará 'salida.txt' con
  el resultado (ej: Nombre: Ana, Edad: 25).

- Caso 2: 'entrada.txt' no existe
  Si el archivo 'entrada.txt' no se encuentra, el programa lo creará
  automáticamente con un conjunto de datos de ejemplo y luego continuará
  con el procesamiento normal.

------------------------
Manejo de Errores
------------------------

El programa está diseñado para ser robusto y manejar diversas situaciones
de error de forma controlada. Todos los errores son registrados con fecha
y hora en el archivo 'errores.log'.

1. FileNotFoundError (Archivo no encontrado):
   - Causa: El archivo 'entrada.txt' no existe.
   - Manejo: El programa informa al usuario, crea un 'entrada.txt' con
     datos de ejemplo y continúa la ejecución.

2. PermissionError (Permisos denegados):
   - Causa: El programa no tiene los permisos necesarios para leer
     'entrada.txt' o para escribir/crear 'salida.txt' o 'errores.log'.
   - Manejo: Se muestra un mensaje amigable en la consola indicando el
     problema de permisos, se registra el error en 'errores.log' (si es
     posible) y el programa termina de forma segura.

3. ValueError (Formato de datos incorrecto):
   - Causa: Una línea en 'entrada.txt' no sigue el formato 'nombre,edad'
     o la edad no es un número válido (ej: "Carlos,invalido").
   - Manejo: El programa muestra un mensaje indicando qué línea tiene
     un formato incorrecto, la ignora y continúa procesando el resto
     del archivo. El error específico se registra en 'errores.log'.

4. Excepciones Genéricas (Otros errores):
   - Causa: Cualquier otro error inesperado, como un disco lleno, un
     archivo dañado que no se puede leer, etc.
   - Manejo: Se captura el error, se muestra un mensaje genérico al
     usuario para informarle del problema y se registra el detalle
     técnico del error en 'errores.log' para su posterior análisis.

El uso de bloques `try-except-finally` garantiza que el programa no se
interrumpa bruscamente y que siempre se informe al usuario y se registren
los detalles del problema. El bloque `finally` asegura que el mensaje
"--- Proceso finalizado ---" se muestre siempre al terminar,
independientemente de si hubo errores o no.
