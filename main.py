import ctypes


# ==============================================================================
# 1. REGISTRO / ESTRUCTURA DE DATOS (Clase 1: Encapsulamiento)
# ==============================================================================
class TurnoPaciente:
  """Representa el registro (struct) de un turno médico con atributos encapsulados."""

  def __init__(
      self,
      cedula: str,
      nombres: str,
      edad: int,
      especialidad: str,
      dia_idx: int,
      hora_idx: int,
      valor_consulta: float,
      prioritaria: bool,
      codigo_triaje: str,
  ):
    self.__cedula = cedula  # Texto (str)
    self.__nombres = nombres  # Texto (str)
    self.__edad = edad  # Entero (int)
    self.__especialidad = especialidad  # Texto (str)
    self.__dia_idx = dia_idx  # Entero (int) -> índice para la matriz
    self.__hora_idx = hora_idx  # Entero (int) -> índice para la matriz
    self.__valor_consulta = valor_consulta  # Real (float)
    self.__prioritaria = prioritaria  # Lógico (bool)
    self.__codigo_triaje = codigo_triaje  # Carácter (char simulado de len 1)

  # Getters (Acceso controlado a atributos privados)
  def get_cedula(self) -> str:
    return self.__cedula

  def get_nombres(self) -> str:
    return self.__nombres

  def get_edad(self) -> int:
    return self.__edad

  def get_especialidad(self) -> str:
    return self.__especialidad

  def get_dia_idx(self) -> int:
    return self.__dia_idx

  def get_hora_idx(self) -> int:
    return self.__hora_idx

  def get_valor_consulta(self) -> float:
    return self.__valor_consulta

  def is_prioritaria(self) -> bool:
    return self.__prioritaria

  def get_codigo_triaje(self) -> str:
    return self.__codigo_triaje

  # Setters con validación básica
  def set_valor_consulta(self, nuevo_valor: float):
    if nuevo_valor >= 0:
      self.__valor_consulta = nuevo_valor


# ==============================================================================
# 2. GESTOR DEL SISTEMA (Clase 2: Vectores y Matrices Estáticas)
# ==============================================================================
class SistemaClinica:
  """Gestiona los turnos usando vectores estáticos (ctypes) y matrices bidimensionales."""

  def __init__(self, capacidad_maxima: int = 20):
    self.__capacidad = capacidad_maxima
    self.__contador = 0

    # VECTOR ESTÁTICO de objetos TurnoPaciente (usando ctypes para evitar listas dinámicas)
    TipoVectorTurnos = ctypes.py_object * self.__capacidad
    self.__vector_turnos = TipoVectorTurnos()
    for i in range(self.__capacidad):
      self.__vector_turnos[i] = None

    # VECTORES ESTÁTICOS auxiliares para cabeceras de la matriz
    TipoDias = ctypes.py_object * 5
    self.__dias = TipoDias("Lunes", "Martes", "Miércoles", "Jueves", "Viernes")

    TipoHoras = ctypes.py_object * 4
    self.__horas = TipoHoras("08:00", "10:00", "14:00", "16:00")

    # MATRIZ ESTÁTICA 5x4 (5 días x 4 horarios) de enteros (0 = Libre, 1 = Ocupado)
    FilaMatriz = ctypes.c_int * 4
    MatrizHorarios = FilaMatriz * 5
    self.__matriz_disponibilidad = MatrizHorarios()

    # Inicializar matriz en 0 (Disponible)
    for f in range(5):
      for c in range(4):
        self.__matriz_disponibilidad[f][c] = 0

  # --- MÉTODOS DE VALIDACIÓN ---
  def __leer_entero(self, mensaje: str, minimo: int, maximo: int) -> int:
    while True:
      try:
        entrada = input(mensaje).strip()
        # CONVERSIÓN DE TIPOS explícita: str -> int
        valor = int(entrada)
        if minimo <= valor <= maximo:
          return valor
        print(f"Error: El número debe estar entre {minimo} y {maximo}.")
      except ValueError:
        print("Error: Entrada inválida. Debe ingresar un número entero.")

  def __leer_real(self, mensaje: str) -> float:
    while True:
      try:
        entrada = input(mensaje).strip()
        # CONVERSIÓN DE TIPOS explícita: str -> float
        valor = float(entrada)
        if valor > 0:
          return valor
        print("Error: El valor debe ser mayor a 0.")
      except ValueError:
        print("Error: Entrada inválida. Ingrese un valor decimal (ej. 25.50).")

  def __leer_caracter(self, mensaje: str) -> str:
    while True:
      entrada = input(mensaje).strip().upper()
      if len(entrada) == 1 and entrada in ("A", "B", "C"):
        # CONVERSIÓN DE TIPOS: str -> c_char (carácter de 1 byte) -> str
        char_c = ctypes.c_char(entrada.encode("utf-8"))
        return char_c.value.decode("utf-8")
      print(
          "Error: Debe ingresar exactamente un carácter válido (A = Urgente, B ="
          " Media, C = Normal)."
      )

  def __leer_booleano(self, mensaje: str) -> bool:
    while True:
      entrada = input(mensaje).strip().upper()
      if entrada == "S":
        return True
      elif entrada == "N":
        return False
      print("Error: Responda únicamente con 'S' (Sí) o 'N' (No).")

  def __leer_texto(self, mensaje: str, solo_digitos: bool = False) -> str:
    while True:
      entrada = input(mensaje).strip()
      if not entrada:
        print("Error: El campo no puede quedar vacío.")
        continue
      if solo_digitos and (not entrada.isdigit() or len(entrada) != 10):
        print("Error: La cédula debe contener exactamente 10 dígitos numéricos.")
        continue
      return entrada

  # --- OPCIONES DEL MENÚ ---
  def registrar_turno(self):
    print("\n--- REGISTRO DE NUEVO TURNO ---")
    if self.__contador >= self.__capacidad:
      print("Error: Capacidad máxima de turnos alcanzada en el vector.")
      return

    cedula = self.__leer_texto(
        "Ingrese cédula (10 dígitos): ", solo_digitos=True
    )
    nombres = self.__leer_texto("Ingrese nombres completos: ")
    edad = self.__leer_entero("Ingrese edad del paciente (0-120): ", 0, 120)
    especialidad = self.__leer_texto("Ingrese especialidad médica: ")

    print("\nSeleccione el Día:")
    for i in range(5):
      print(f"  {i + 1}. {self.__dias[i]}")
    dia_idx = self.__leer_entero("Opción de día (1-5): ", 1, 5) - 1

    print("\nSeleccione el Horario:")
    for j in range(4):
      print(f"  {j + 1}. {self.__horas[j]}")
    hora_idx = self.__leer_entero("Opción de horario (1-4): ", 1, 4) - 1

    # Verificar disponibilidad en la matriz
    if self.__matriz_disponibilidad[dia_idx][hora_idx] == 1:
      print(
          f"\n[!] Lo sentimos, el turno del {self.__dias[dia_idx]} a las"
          f" {self.__horas[hora_idx]} ya está OCUPADO."
      )
      return

    valor = self.__leer_real("Ingrese valor de la consulta ($): ")
    prioritaria = self.__leer_booleano("¿Requiere atención prioritaria? (S/N): ")
    triaje = self.__leer_caracter(
        "Ingrese código de triaje (carácter A, B o C): "
    )

    # Crear el registro y almacenarlo en el vector estático
    nuevo_turno = TurnoPaciente(
        cedula,
        nombres,
        edad,
        especialidad,
        dia_idx,
        hora_idx,
        valor,
        prioritaria,
        triaje,
    )
    self.__vector_turnos[self.__contador] = nuevo_turno
    self.__contador += 1

    # Actualizar la matriz de disponibilidad
    self.__matriz_disponibilidad[dia_idx][hora_idx] = 1
    print("\n[OK] Turno registrado exitosamente.")

  def visualizar_turnos(self):
    print("\n--- LISTADO DE TURNOS REGISTRADOS ---")
    if self.__contador == 0:
      print("No existen turnos registrados en el sistema.")
      return

    print(
        f"{'CÉDULA':<12} | {'PACIENTE':<20} | {'EDAD':<4} | {'ESPECIALIDAD':<15}"
        f" | {'DÍA/HORA':<16} | {'VALOR':<8} | {'PRIO':<4} | {'TRIAJE'}"
    )
    print("-" * 102)
    for i in range(self.__contador):
      t = self.__vector_turnos[i]
      prio_str = "Sí" if t.is_prioritaria() else "No"
      fecha_hora = f"{self.__dias[t.get_dia_idx()]} {self.__horas[t.get_hora_idx()]}"
      print(
          f"{t.get_cedula():<12} | {t.get_nombres():<20} |"
          f" {t.get_edad():<4} | {t.get_especialidad():<15} |"
          f" {fecha_hora:<16} | ${t.get_valor_consulta():<7.2f} |"
          f" {prio_str:<4} | {t.get_codigo_triaje()}"
      )

  def consultar_por_criterio(self):
    print("\n--- CONSULTAR TURNO POR CÉDULA ---")
    if self.__contador == 0:
      print("No hay registros para consultar.")
      return

    criterio = self.__leer_texto("Ingrese el número de cédula a buscar: ")
    encontrado = False

    # Búsqueda secuencial en el vector estático
    for i in range(self.__contador):
      t = self.__vector_turnos[i]
      if t.get_cedula() == criterio:
        print("\n>>> REGISTRO ENCONTRADO <<<")
        print(f"Paciente     : {t.get_nombres()} ({t.get_edad()} años)")
        print(f"Especialidad : {t.get_especialidad()}")
        print(
            f"Horario      : {self.__dias[t.get_dia_idx()]} a las"
            f" {self.__horas[t.get_hora_idx()]}"
        )
        print(f"Valor        : ${t.get_valor_consulta():.2f}")
        print(f"Prioritaria  : {'Sí' if t.is_prioritaria() else 'No'}")
        print(f"Triaje       : {t.get_codigo_triaje()}")
        encontrado = True
        break

    if not encontrado:
      print("No se encontró ningún turno asociado a esa cédula.")

  def mostrar_reporte_resumen(self):
    print("\n--- REPORTE DE DISPONIBILIDAD DE TURNOS (MATRIZ 5x4) ---")
    encabezado = f"{'HORARIO':<10} | " + " | ".join(
        f"{self.__dias[d]:<10}" for d in range(5)
    )
    print(encabezado)
    print("-" * len(encabezado))

    libres = 0
    ocupados = 0

    # Recorrido de la matriz bidimensional
    for h in range(4):
      fila_str = f"{self.__horas[h]:<10} | "
      celdas = []
      for d in range(5):
        estado = self.__matriz_disponibilidad[d][h]
        if estado == 0:
          celdas.append(f"{'LIBRE':<10}")
          libres += 1
        else:
          celdas.append(f"{'OCUPADO':<10}")
          ocupados += 1
      print(fila_str + " | ".join(celdas))

    print("-" * len(encabezado))
    print(
        f"Total espacios disponibles: {libres} | Total espacios ocupados:"
        f" {ocupados}"
    )

  def ejecutar(self):
    while True:
      print("\n==========================================")
      print("   SISTEMA DE GESTIÓN DE TURNOS CLÍNICA")
      print("==========================================")
      print("1. Registrar turno")
      print("2. Visualizar todos los turnos")
      print("3. Consultar turno por cédula")
      print("4. Mostrar reporte de disponibilidad (Matriz)")
      print("5. Salir")

      opcion = self.__leer_entero("Seleccione una opción (1-5): ", 1, 5)

      if opcion == 1:
        self.registrar_turno()
      elif opcion == 2:
        self.visualizar_turnos()
      elif opcion == 3:
        self.consultar_por_criterio()
      elif opcion == 4:
        self.mostrar_reporte_resumen()
      elif opcion == 5:
        print("Saliendo del sistema. ¡Hasta pronto!")
        break


# ==============================================================================
# PUNTO DE ENTRADA DEL PROGRAMA
# ==============================================================================
if __name__ == "__main__":
  app = SistemaClinica(capacidad_maxima=20)
  app.ejecutar()