
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl


# ==========================================
# 1. DEFINICIÓN DE LAS VARIABLES
# ==========================================

# Variables de entrada
estres = ctrl.Antecedent(
    np.arange(0, 40.1, 0.1),
    'estres'
)

descanso = ctrl.Antecedent(
    np.arange(0, 10.1, 0.1),
    'descanso'
)

carga_academica = ctrl.Antecedent(
    np.arange(0, 10.1, 0.1),
    'carga_academica'
)

# Variable de salida
orientacion = ctrl.Consequent(
    np.arange(0, 10.1, 0.1),
    'orientacion'
)


# ==========================================
# 2. FUNCIONES DE PERTENENCIA
# ==========================================

# Estrés percibido (PSS-10): 0 a 40
estres['bajo'] = fuzz.trapmf(
    estres.universe, [0, 0, 8, 16]
)

estres['medio'] = fuzz.trimf(
    estres.universe, [10, 20, 30]
)

estres['alto'] = fuzz.trapmf(
    estres.universe, [24, 32, 40, 40]
)


# Calidad del descanso: 0 a 10
descanso['mala'] = fuzz.trapmf(
    descanso.universe, [0, 0, 2, 5]
)

descanso['regular'] = fuzz.trimf(
    descanso.universe, [3, 5, 7]
)

descanso['buena'] = fuzz.trapmf(
    descanso.universe, [6, 8, 10, 10]
)


# Carga académica: 0 a 10
carga_academica['baja'] = fuzz.trapmf(
    carga_academica.universe, [0, 0, 2, 5]
)

carga_academica['media'] = fuzz.trimf(
    carga_academica.universe, [3, 5, 7]
)

carga_academica['alta'] = fuzz.trapmf(
    carga_academica.universe, [6, 8, 10, 10]
)


# Nivel de orientación: 0 a 10
orientacion['basica'] = fuzz.trapmf(
    orientacion.universe, [0, 0, 2.5, 5]
)

orientacion['moderada'] = fuzz.trimf(
    orientacion.universe, [3, 5, 7]
)

orientacion['prioritaria'] = fuzz.trapmf(
    orientacion.universe, [5, 7.5, 10, 10]
)


# ==========================================
# 3. BASE DE REGLAS DIFUSAS
# ==========================================

# Las categorías se ordenan según su nivel de riesgo.
niveles_estres = ['bajo', 'medio', 'alto']
niveles_descanso = ['buena', 'regular', 'mala']
niveles_carga = ['baja', 'media', 'alta']

# Relación entre nivel de riesgo y orientación.
salidas = {
    0: 'basica',
    1: 'moderada',
    2: 'prioritaria'
}

reglas = []

for nivel_e, valor_e in zip(niveles_estres, [0, 1, 2]):
    for nivel_d, valor_d in zip(niveles_descanso, [0, 1, 2]):
        for nivel_c, valor_c in zip(niveles_carga, [0, 1, 2]):

            # Se toma el nivel de riesgo más alto.
            riesgo = max(valor_e, valor_d, valor_c)

            regla = ctrl.Rule(
                estres[nivel_e]
                & descanso[nivel_d]
                & carga_academica[nivel_c],
                orientacion[salidas[riesgo]]
            )

            reglas.append(regla)


# ==========================================
# 4. CONSTRUCCIÓN DEL SISTEMA DIFUSO
# ==========================================

sistema_difuso = ctrl.ControlSystem(reglas)


# ==========================================
# 5. FUNCIÓN PARA EVALUAR EL BIENESTAR
# ==========================================

def evaluar_bienestar(puntaje_estres, calidad_descanso, carga):

    # Validación de los valores recibidos.
    if not 0 <= puntaje_estres <= 40:
        raise ValueError("El estrés debe estar entre 0 y 40.")

    if not 0 <= calidad_descanso <= 10:
        raise ValueError("El descanso debe estar entre 0 y 10.")

    if not 0 <= carga <= 10:
        raise ValueError("La carga académica debe estar entre 0 y 10.")

    # Crear una simulación del sistema.
    simulacion = ctrl.ControlSystemSimulation(sistema_difuso)

    # Introducir los valores de entrada.
    simulacion.input['estres'] = puntaje_estres
    simulacion.input['descanso'] = calidad_descanso
    simulacion.input['carga_academica'] = carga

    # Ejecutar la inferencia difusa.
    simulacion.compute()

    # Obtener el resultado numérico.
    valor_orientacion = float(simulacion.output['orientacion'])

    # Calcular el grado de pertenencia del resultado.
    grados = {
        termino: float(
            fuzz.interp_membership(
                orientacion.universe,
                orientacion[termino].mf,
                valor_orientacion
            )
        )
        for termino in orientacion.terms
    }

    # Identificar la categoría con mayor pertenencia.
    etiqueta = max(grados, key=grados.get)

    return {
        'valor': round(valor_orientacion, 2),
        'etiqueta': etiqueta,
        'grados': grados
    }


# ==========================================
# 6. INFORMACIÓN DEL SISTEMA
# ==========================================

NUMERO_REGLAS = len(reglas)
