Sistema de Turnos de Clínica - Práctica Estructuras de Datos
Aplicación de consola desarrollada en Python utilizando Programación Orientada a Objetos (POO) y estructuras de datos estáticas (`ctypes`), implementando registros encapsulados, vectores de tamaño fijo y una matriz bidimensional para el control de disponibilidad horaria.

Objetivo de la práctica
General:
Desarrollar y defender una aplicación que permita registrar y consultar información de un contexto real, utilizando las estructuras de datos de la unidad y justificando los tipos de datos seleccionados.

Específicos:
- Identificar los datos del problema y asignar a cada uno un tipo adecuado.
- Organizar la información con clases, registros o estructuras, vectores y matrices.
- Validar las entradas, controlar errores y comprobar el funcionamiento mediante pruebas.
- Explicar y defender en un video la solución desarrollada y las decisiones de diseño.

Estructura del proyecto
sistema_turnos_clinica/
├── main.py
└── README.md

Funcionalidades implementadas
- Menú interactivo por consola con opciones para registrar, visualizar, consultar, reportar y salir.
- Registro de pacientes encapsulado en la clase `TurnoPaciente` (cédula, nombres, edad, especialidad, día, hora, valor de consulta, atención prioritaria y código de triaje).
- Almacenamiento secuencial mediante vector estático (`ctypes.py_object * N`) con capacidad máxima definida.
- Matriz estática bidimensional de 5x4 (`ctypes.c_int * 4 * 5`) que representa 5 días laborables y 4 bloques horarios.
- Validación automática de choque de horarios antes de confirmar el registro de un turno.
- Búsqueda secuencial por número de cédula dentro del vector estático.
- Reporte de resumen tabular que recorre la matriz para mostrar espacios libres y ocupados.

Flujo funcional
Usuario ↓ Selección de opción en menú ↓ Validación y conversión de tipos (`try-except`) ↓ Verificación en Matriz 5x4 ↓ Instancia de `TurnoPaciente` ↓ Almacenamiento en Vector Estático ↓ Actualización de Matriz y reporte visual

Ejecución
Desde la carpeta del proyecto (o ejecutando Run 'main' en PyCharm):
python main.py

Datos de prueba sugeridos
- Cédula: 1712345678 (10 dígitos numéricos)
- Nombres: María López
- Edad: 34
- Especialidad: Cardiología
- Día / Horario: 1 (Lunes) / 1 (08:00)
- Valor de consulta: 25.50
- Atención prioritaria: S
- Código de triaje: A (opciones válidas: A, B o C)

Reglas de diseño
- `TurnoPaciente` modela el registro de datos con atributos privados (`__atributo`) y acceso controlado mediante getters y setters.
- `SistemaClinica` encapsula el vector estático de turnos, los vectores auxiliares de días/horas, la matriz de disponibilidad y toda la lógica de negocio.
- No se utilizan colecciones dinámicas (`list`, `dict`, `tuple`) para el almacenamiento principal, respetando las restricciones de la unidad.
- Todo ingreso por teclado pasa por métodos de validación privados que controlan errores de formato y rango.