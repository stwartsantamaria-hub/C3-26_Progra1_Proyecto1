# Misión Órbita — Sistema Integrado (Avance 3)

**Curso:** SOFT-01 Principios de Programación 1 — Sección SCV6  
**Estudiante:** Stwart Santamaria Artavia  
**Modalidad:** Individual (Componentes A, B, C, D, E y F)  
**Rama de desarrollo:** `avance3-sistema-integrado`  

---

## Descripción del Proyecto

**Misión Órbita** es un simulador de gestión de misiones espaciales desarrollado en Python bajo un paradigma modular estricto. El sistema permite planificar múltiples expediciones consecutivas hacia distintos cuerpos celestes (*Luna*, *Marte* y *Europa*), evaluar la viabilidad logística según los recursos disponibles, ejecutar el viaje de ida, realizar actividades científicas en superficie registradas en una bitácora, simular el viaje de regreso día a día con evaluación de supervivencia ante emergencias y emitir un informe estadístico consolidado al cierre de operaciones.

---

## Arquitectura del Sistema (29 Funciones)

El código fuente principal (`avance3/mision_orbita.py`) está estructurado en **6 componentes funcionales** utilizando exclusivamente estructuras nativas de Python (tuplas, listas, matrices, ciclos `for`/`while` y condicionales `if-elif-else`):

* **Componente A — Preparación y Autorización (5 funciones):**
  * `mostrar_destinos()`
  * `leer_recursos()`
  * `calcular_requeridos(dias_viaje, tripulantes)`
  * `mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes, disponibles, requeridos)`
  * `autorizar_lanzamiento(disponibles, requeridos)`
* **Componente B — Viaje de Ida (5 funciones):**
  * `calcular_consumo_diario(tripulantes)`
  * `viajar_al_destino(recursos, dias_viaje, tripulantes)`
  * `recursos_alcanzan(recursos, consumo)`
  * `simular_trayecto(recursos, dias, tripulantes)`
  * `mostrar_recursos(recursos)`
* **Componente C — Exploración Científica y Bitácora (7 funciones):**
  * `mostrar_actividades()`
  * `actividad_viable(recursos, indice_actividad)`
  * `ejecutar_actividad(recursos, indice_actividad)`
  * `registrar_actividad(bitacora, numero_actividad, nombre_actividad, puntos)`
  * `mostrar_bitacora(bitacora)`
  * `calcular_puntos(bitacora)`
  * `explorar(recursos)`
* **Componente D — Viaje de Regreso y Supervivencia (5 funciones):**
  * `calcular_dias_supervivencia(recursos, tripulantes)`
  * `identificar_recurso_critico(recursos, tripulantes)`
  * `evaluar_varados(recursos, tripulantes)`
  * `clasificar_resultado(dias_completados, dias_viaje)`
  * `viajar_de_regreso(recursos, dias_viaje, tripulantes)`
* **Componente E — Historial e Informe Final (5 funciones):**
  * `registrar_mision(historial, mision)`
  * `mostrar_historial(historial)`
  * `contar_por_resultado(historial, resultado)`
  * `mision_mas_exitosa(historial)`
  * `mostrar_informe(historial)`
* **Componente F — Control de Misión y Programa Principal (2 funciones):**
  * `ejecutar_mision(numero)`
  * `main()`

---

## Estructura del Repositorio

```text
Mision-Orbita/
├── avance1/                  # Prototipo inicial (Planificación básica)
├── avance2/                  # Simulación de trayectos y exploración
├── avance3/
│   └── mision_orbita.py      # Sistema integrado completo (29 funciones)
└── README.md                 # Documentación general del repositorio
```

---

## Requisitos y Ejecución

* **Requisitos:** Python 3.x (no requiere librerías externas).
* **Ejecución desde terminal:**
  ```bash
  python avance3/mision_orbita.py
  ```

---

## Estados Oficiales de Misión (`RESULTADOS`)

1. **`Regreso exitoso`:** La nave completa la totalidad de días del trayecto de vuelta con recursos suficientes.
2. **`Regreso interrumpido`:** La nave avanza al menos 1 día de retorno pero agota algún recurso antes de llegar; activa el diagnóstico de supervivencia.
3. **`Tripulación varada`:** La nave no logra completar ni el primer día de regreso (`0` días); evalúa autonomía vital y recurso crítico.
4. **`No autorizada`:** Los recursos iniciales ingresados no cubren los mínimos requeridos para el viaje redondo y reservas de seguridad.
5. **`No planificada`:** El operador selecciona un destino fuera del catálogo válido.