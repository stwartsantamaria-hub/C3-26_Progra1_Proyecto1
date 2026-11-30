# ==============================================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV6
# Integrantes: Stwart Santamaria Artavia
# Fecha: 30/11/2026
# Versión: 4.0
# Descripción: Sistema integrado Misión Órbita (Componentes A, B, C, D, E y F:
#              Preparación, Viaje de ida, Exploración con bitácora, Regreso y
#              supervivencia, Reporte final ordenado y Menú principal).
# ==============================================================================

# --- DECLARACIÓN DE CONSTANTES ---
DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))

# Cada actividad: (nombre, combustible, energía, provisiones, puntos)
ACTIVIDADES = (
    ("Analizar terreno", 0, 8, 0, 10),
    ("Recolectar muestra", 0, 12, 2, 20),
    ("Realizar observación", 0, 5, 0, 8),
    ("Sobrevolar la zona", 15, 3, 0, 25)
)

RECURSOS = ("combustible", "oxígeno", "energía", "provisiones")
RECURSOS_VITALES = ("oxígeno", "energía", "provisiones")
RESULTADOS = (
    "Regreso exitoso",
    "Regreso interrumpido",
    "Tripulación varada",
    "No autorizada",
    "No planificada"
)

# Columnas de DESTINOS: (nombre, dias)
DES_NOMBRE = 0
DES_DIAS = 1

# Columnas de ACTIVIDADES: (nombre, combustible, energía, provisiones, puntos)
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4

# Posición de cada recurso en las listas recursos, requeridos y consumo
COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3

# Columnas de la matriz bitacora: [numero, actividad, puntos]
BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2

# Columnas de la matriz historial: [numero, nombre, destino, resultado, puntos]
MIS_NUMERO = 0
MIS_NOMBRE = 1
MIS_DESTINO = 2
MIS_RESULTADO = 3
MIS_PUNTOS = 4

# Constantes numéricas de fórmulas y reglas del sistema
CANTIDAD_TRAYECTOS = 2
CONSUMO_COMBUSTIBLE_DIARIO = 8
CONSUMO_OXIGENO_DIARIO_TRIPULANTE = 2
CONSUMO_ENERGIA_DIARIA = 5
CONSUMO_PROVISIONES_DIARIAS_TRIPULANTE = 1

RESERVA_COMBUSTIBLE = 10
OXIGENO_EMERGENCIA = 5
ENERGIA_EXPLORACION = 10
PROVISIONES_ADICIONALES = 3
MARGEN_MINIMO_COMBUSTIBLE = 10

NOMBRE_ACTIVIDAD_MUESTRA = "Recolectar muestra"
DESTINO_NO_PLANIFICADO = "Ninguno"
OPCION_PLANIFICAR = 1
OPCION_HISTORIAL = 2
OPCION_SALIR = 3


# ==============================================================================
# COMPONENTE A: PREPARACIÓN Y AUTORIZACIÓN
# ==============================================================================

def mostrar_destinos():
    """Muestra la lista numerada de destinos disponibles y su duración de ida."""
    print("Destinos disponibles:")
    for indice in range(len(DESTINOS)):
        nombre_destino = DESTINOS[indice][DES_NOMBRE]
        dias_destino = DESTINOS[indice][DES_DIAS]
        print(str(indice + 1) + ". " + nombre_destino + " (" + str(dias_destino) + " días)")


def leer_recursos():
    """Solicita las cantidades disponibles de cada recurso y devuelve una lista."""
    disponibles = []
    for nombre_recurso in RECURSOS:
        cantidad = int(input("Cantidad disponible de " + nombre_recurso + ": "))
        disponibles.append(cantidad)
    return disponibles


def calcular_requeridos(dias_viaje, tripulantes):
    """Calcula los recursos mínimos requeridos para ida, exploración y regreso."""
    combustible_req = (dias_viaje * CONSUMO_COMBUSTIBLE_DIARIO * CANTIDAD_TRAYECTOS) + RESERVA_COMBUSTIBLE
    oxigeno_req = (dias_viaje * CANTIDAD_TRAYECTOS * CONSUMO_OXIGENO_DIARIO_TRIPULANTE * tripulantes) + OXIGENO_EMERGENCIA
    energia_req = (dias_viaje * CONSUMO_ENERGIA_DIARIA * CANTIDAD_TRAYECTOS) + ENERGIA_EXPLORACION
    provisiones_req = (dias_viaje * tripulantes * CANTIDAD_TRAYECTOS) + PROVISIONES_ADICIONALES

    requeridos = [combustible_req, oxigeno_req, energia_req, provisiones_req]
    return requeridos


def mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes, disponibles, requeridos):
    """Muestra el resumen comparativo de recursos y el margen de combustible."""
    print("Misión:", nombre_mision)
    print("Destino:", nombre_destino)
    print("Duración del viaje de ida:", dias_viaje, "días")
    print("Tripulantes:", tripulantes)

    for indice in range(len(RECURSOS)):
        nombre_recurso = RECURSOS[indice].capitalize()
        print(nombre_recurso + ": disponible " + str(disponibles[indice]) + " | requerido " + str(requeridos[indice]))

    margen_combustible = disponibles[COMBUSTIBLE] - requeridos[COMBUSTIBLE]
    print("Margen adicional de combustible:", margen_combustible, "unidades")

    if margen_combustible < MARGEN_MINIMO_COMBUSTIBLE:
        print("Advertencia: el margen adicional de combustible es bajo.")


def autorizar_lanzamiento(disponibles, requeridos):
    """Verifica que todos los recursos disponibles cubran los requeridos."""
    autorizado = True
    for indice in range(len(RECURSOS)):
        if disponibles[indice] < requeridos[indice]:
            autorizado = False
    return autorizado


# ==============================================================================
# COMPONENTE B: VIAJE DE IDA
# ==============================================================================

def calcular_consumo_diario(tripulantes):
    """Calcula el consumo diario de cada recurso según la cantidad de tripulantes."""
    consumo = [
        CONSUMO_COMBUSTIBLE_DIARIO,
        CONSUMO_OXIGENO_DIARIO_TRIPULANTE * tripulantes,
        CONSUMO_ENERGIA_DIARIA,
        CONSUMO_PROVISIONES_DIARIAS_TRIPULANTE * tripulantes
    ]
    return consumo


def viajar_al_destino(recursos, dias_viaje, tripulantes):
    """Descuenta directamente los recursos consumidos en el viaje de ida."""
    consumo = calcular_consumo_diario(tripulantes)
    for indice in range(len(RECURSOS)):
        recursos[indice] = recursos[indice] - (consumo[indice] * dias_viaje)
    return recursos


def recursos_alcanzan(recursos, consumo):
    """Verifica si los recursos actuales cubren el consumo de un día."""
    alcanzan = True
    for indice in range(len(RECURSOS)):
        if recursos[indice] < consumo[indice]:
            alcanzan = False
    return alcanzan


def simular_trayecto(recursos, dias, tripulantes):
    """Simula día a día un trayecto mientras alcancen los recursos."""
    consumo = calcular_consumo_diario(tripulantes)
    dias_completados = 0
    puede_continuar = True

    while dias_completados < dias and puede_continuar:
        if recursos_alcanzan(recursos, consumo):
            for indice in range(len(RECURSOS)):
                recursos[indice] = recursos[indice] - consumo[indice]
            dias_completados = dias_completados + 1
            print(
                "Día", dias_completados,
                "| Combustible:", recursos[COMBUSTIBLE],
                "| Oxígeno:", recursos[OXIGENO],
                "| Energía:", recursos[ENERGIA],
                "| Provisiones:", recursos[PROVISIONES]
            )
        else:
            puede_continuar = False

    return dias_completados


def mostrar_recursos(recursos):
    """Muestra las unidades restantes de cada recurso en formato de lista."""
    print("Recursos restantes:")
    for indice in range(len(RECURSOS)):
        nombre_recurso = RECURSOS[indice].capitalize()
        print("- " + nombre_recurso + ": " + str(recursos[indice]) + " unidades")


# ==============================================================================
# COMPONENTE C: EXPLORACIÓN CON BITÁCORA
# ==============================================================================

def mostrar_menu_actividades():
    """Muestra las actividades científicas disponibles y la opción de finalizar."""
    for indice in range(len(ACTIVIDADES)):
        print(str(indice + 1) + ". " + ACTIVIDADES[indice][ACT_NOMBRE])
    print(str(len(ACTIVIDADES) + 1) + ". Finalizar exploración")


def explorar(recursos):
    """Gestiona el ciclo de exploración en superficie y construye la bitácora."""
    bitacora = []
    opcion_finalizar = len(ACTIVIDADES) + 1
    explorando = True

    while explorando:
        mostrar_menu_actividades()
        opcion = int(input("Seleccione una actividad: "))

        if opcion == opcion_finalizar:
            print("Exploración finalizada por la tripulación.")
            explorando = False
        elif opcion < 1 or opcion > len(ACTIVIDADES):
            print("Opción no válida.")
        else:
            indice_act = opcion - 1
            costo_combustible = ACTIVIDADES[indice_act][ACT_COMBUSTIBLE]
            costo_energia = ACTIVIDADES[indice_act][ACT_ENERGIA]
            costo_provisiones = ACTIVIDADES[indice_act][ACT_PROVISIONES]

            if (
                recursos[COMBUSTIBLE] >= costo_combustible
                and recursos[ENERGIA] >= costo_energia
                and recursos[PROVISIONES] >= costo_provisiones
            ):
                recursos[COMBUSTIBLE] = recursos[COMBUSTIBLE] - costo_combustible
                recursos[ENERGIA] = recursos[ENERGIA] - costo_energia
                recursos[PROVISIONES] = recursos[PROVISIONES] - costo_provisiones

                nombre_actividad = ACTIVIDADES[indice_act][ACT_NOMBRE]
                puntos_actividad = ACTIVIDADES[indice_act][ACT_PUNTOS]
                numero_registro = len(bitacora) + 1
                bitacora.append([numero_registro, nombre_actividad, puntos_actividad])

                print("Actividad realizada: " + nombre_actividad + ". Puntos obtenidos: " + str(puntos_actividad))
            else:
                print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")
                explorando = False

    return bitacora


def contar_actividad(bitacora, nombre_actividad):
    """Cuenta cuántas veces se realizó una actividad específica en la bitácora."""
    cantidad = 0
    for fila in bitacora:
        if fila[BIT_ACTIVIDAD] == nombre_actividad:
            cantidad = cantidad + 1
    return cantidad


def calcular_puntos(bitacora):
    """Suma y devuelve el total de puntos científicos obtenidos en la bitácora."""
    total_puntos = 0
    for fila in bitacora:
        total_puntos = total_puntos + fila[BIT_PUNTOS]
    return total_puntos


def mostrar_resumen_exploracion(bitacora, recursos):
    """Muestra las métricas consolidadas de la exploración y los recursos restantes."""
    print("Actividades realizadas:", len(bitacora))
    print("Muestras recolectadas:", contar_actividad(bitacora, NOMBRE_ACTIVIDAD_MUESTRA))
    print("Puntos científicos:", calcular_puntos(bitacora))
    mostrar_recursos(recursos)


# ==============================================================================
# COMPONENTE D: REGRESO Y SUPERVIVENCIA
# ==============================================================================

def puede_regresar(recursos, dias_viaje):
    """Determina si el combustible actual alcanza para cubrir el viaje de regreso."""
    combustible_necesario = dias_viaje * CONSUMO_COMBUSTIBLE_DIARIO
    suficiente = recursos[COMBUSTIBLE] >= combustible_necesario
    return suficiente


def calcular_supervivencia(recursos, tripulantes):
    """Calcula los días completos de supervivencia por cada recurso vital."""
    dias_oxigeno = recursos[OXIGENO] // (tripulantes * CONSUMO_OXIGENO_DIARIO_TRIPULANTE)
    dias_energia = recursos[ENERGIA] // CONSUMO_ENERGIA_DIARIA
    dias_provisiones = recursos[PROVISIONES] // (tripulantes * CONSUMO_PROVISIONES_DIARIAS_TRIPULANTE)

    dias_por_recurso = [dias_oxigeno, dias_energia, dias_provisiones]
    return dias_por_recurso


def obtener_limitantes(dias_por_recurso, minimo):
    """Devuelve una lista con los nombres de los recursos vitales iguales al mínimo."""
    limitantes = []
    for indice in range(len(RECURSOS_VITALES)):
        if dias_por_recurso[indice] == minimo:
            limitantes.append(RECURSOS_VITALES[indice])
    return limitantes


def regresar(recursos, dias_viaje, tripulantes):
    """Ejecuta el retorno a la Tierra o evalúa la supervivencia si quedan varados."""
    print("=== REGRESO ===")
    resultado = ""

    if puede_regresar(recursos, dias_viaje):
        dias_completados = simular_trayecto(recursos, dias_viaje, tripulantes)
        if dias_completados == dias_viaje:
            print("La tripulación regresó exitosamente a la Tierra.")
            mostrar_recursos(recursos)
            resultado = RESULTADOS[0]
        else:
            dia_interrupcion = dias_completados + 1
            print("El regreso se interrumpió en el día " + str(dia_interrupcion) + ".")
            consumo = calcular_consumo_diario(tripulantes)
            for indice in range(len(RECURSOS)):
                if recursos[indice] < consumo[indice]:
                    print("Recurso insuficiente:", RECURSOS[indice])
            print("La tripulación no completó el regreso.")
            resultado = RESULTADOS[1]
    else:
        print("La tripulación quedó varada en el destino.")
        dias_por_recurso = calcular_supervivencia(recursos, tripulantes)
        for indice in range(len(RECURSOS_VITALES)):
            print("Días por " + RECURSOS_VITALES[indice] + ": " + str(dias_por_recurso[indice]))
        minimo = min(dias_por_recurso)
        limitantes = obtener_limitantes(dias_por_recurso, minimo)
        print("Supervivencia estimada:", minimo, "días")
        print("Recurso(s) limitante(s):", ", ".join(limitantes))
        resultado = RESULTADOS[2]

    return resultado


# ==============================================================================
# COMPONENTE E: REPORTE FINAL ORDENADO
# ==============================================================================

def obtener_puntos_actividad(fila):
    """Devuelve los puntos de una fila de la bitácora para ordenamiento."""
    puntos = fila[BIT_PUNTOS]
    return puntos


def ordenar_bitacora(bitacora):
    """Devuelve una nueva matriz de bitácora ordenada de mayor a menor puntaje."""
    bitacora_ordenada = sorted(bitacora, key=obtener_puntos_actividad, reverse=True)
    return bitacora_ordenada


def mostrar_reporte(mision, bitacora):
    """Muestra el reporte final de la misión y su bitácora ordenada por puntaje."""
    print("=== REPORTE FINAL ===")
    print("Misión:", mision[MIS_NOMBRE])
    print("Destino:", mision[MIS_DESTINO])
    print("Resultado:", mision[MIS_RESULTADO])
    print("Puntos científicos:", mision[MIS_PUNTOS])
    print("Bitácora de exploración (de mayor a menor puntaje):")

    if len(bitacora) == 0:
        print("Sin actividades registradas.")
    else:
        bitacora_ordenada = ordenar_bitacora(bitacora)
        for fila in bitacora_ordenada:
            print(
                "#" + str(fila[BIT_NUMERO]) + " " +
                fila[BIT_ACTIVIDAD] + " - " +
                str(fila[BIT_PUNTOS]) + " puntos"
            )


# ==============================================================================
# COMPONENTE F: MENÚ PRINCIPAL E HISTORIAL DE MISIONES
# ==============================================================================

def ejecutar_mision(numero):
    """Coordina el ciclo completo de una misión y devuelve su registro."""
    print("=== PLANIFICACIÓN ===")
    nombre_mision = input("Nombre de la misión: ")
    tripulantes = int(input("Cantidad de tripulantes: "))
    mostrar_destinos()
    opcion_destino = int(input("Seleccione un destino: "))

    bitacora = []

    if opcion_destino < 1 or opcion_destino > len(DESTINOS):
        print("Opción de destino no válida. La misión no puede planificarse.")
        nombre_destino = DESTINO_NO_PLANIFICADO
        resultado = RESULTADOS[4]
        puntos = 0
    else:
        nombre_destino = DESTINOS[opcion_destino - 1][DES_NOMBRE]
        dias_viaje = DESTINOS[opcion_destino - 1][DES_DIAS]
        recursos = leer_recursos()
        requeridos = calcular_requeridos(dias_viaje, tripulantes)
        mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes, recursos, requeridos)

        if autorizar_lanzamiento(recursos, requeridos):
            print("Lanzamiento autorizado.")
            print("=== VIAJE DE IDA ===")
            recursos = viajar_al_destino(recursos, dias_viaje, tripulantes)
            print("La nave llegó a", nombre_destino, "en", dias_viaje, "días.")
            mostrar_recursos(recursos)

            print("=== EXPLORACIÓN ===")
            bitacora = explorar(recursos)
            mostrar_resumen_exploracion(bitacora, recursos)
            puntos = calcular_puntos(bitacora)

            resultado = regresar(recursos, dias_viaje, tripulantes)
        else:
            print("Lanzamiento no autorizado. La misión debe ser revisada.")
            resultado = RESULTADOS[3]
            puntos = 0

    mision = [numero, nombre_mision, nombre_destino, resultado, puntos]
    mostrar_reporte(mision, bitacora)
    return mision


def mostrar_menu_principal():
    """Muestra las opciones del menú principal del sistema."""
    print("===== MISIÓN ÓRBITA =====")
    print("1. Planificar y ejecutar una misión")
    print("2. Ver historial de misiones")
    print("3. Salir")


def obtener_puntos_mision(mision):
    """Devuelve los puntos de una misión del historial para ordenamiento."""
    puntos = mision[MIS_PUNTOS]
    return puntos


def ordenar_historial(historial):
    """Devuelve una nueva matriz de historial ordenada de mayor a menor puntaje."""
    historial_ordenado = sorted(historial, key=obtener_puntos_mision, reverse=True)
    return historial_ordenado


def linea_mision(mision):
    """Formatea una fila del historial como una cadena de resumen."""
    texto = (
        "#" + str(mision[MIS_NUMERO]) + " " +
        mision[MIS_NOMBRE] + " | " +
        mision[MIS_DESTINO] + " | " +
        mision[MIS_RESULTADO] + " | " +
        str(mision[MIS_PUNTOS]) + " puntos"
    )
    return texto


def mostrar_historial(historial):
    """Muestra el historial de misiones ordenado de mayor a menor puntaje."""
    print("=== HISTORIAL DE MISIONES ===")
    if len(historial) == 0:
        print("No hay misiones registradas.")
    else:
        historial_ordenado = ordenar_historial(historial)
        for mision in historial_ordenado:
            print(linea_mision(mision))


def main():
    """Controla la ejecución principal y el menú del sistema Misión Órbita."""
    historial = []
    ejecutando = True

    while ejecutando:
        mostrar_menu_principal()
        opcion = int(input("Seleccione una opción: "))

        if opcion == OPCION_PLANIFICAR:
            numero_mision = len(historial) + 1
            mision = ejecutar_mision(numero_mision)
            historial.append(mision)
        elif opcion == OPCION_HISTORIAL:
            mostrar_historial(historial)
        elif opcion == OPCION_SALIR:
            print("Fin del sistema Misión Órbita.")
            ejecutando = False
        else:
            print("Opción no válida.")


main()