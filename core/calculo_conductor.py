import math

# Función para calcular la corriente nominal
# Parámetros:
# - potencia_hp: Potencia en caballos de fuerza (HP)
# - tension: Tensión en voltios (V)
# - eficiencia: Eficiencia del sistema (valor entre 0 y 1)
# - fp: Factor de potencia (valor entre 0 y 1)
# Retorna: Corriente nominal en amperios (A)
def calcular_corriente_nominal(potencia_hp, tension, eficiencia, fp):
    potencia_watts = potencia_hp * 746  # Convertir potencia de HP a vatios
    denominador = math.sqrt(3) * tension * eficiencia * fp  # Denominador de la fórmula
    return potencia_watts / denominador  # Corriente nominal calculada

# Función para calcular el calibre del conductor y la caída de tensión
# Parámetros:
# - corriente_nominal: Corriente nominal en amperios (A)
# - longitud: Longitud del conductor en metros (m)
# - tension: Tensión en voltios (V)
# Retorna:
# - calibre_recomendado: Calibre del conductor recomendado
# - caida_tension_porcentaje: Caída de tensión en porcentaje
# - excede_tabla: Booleano que indica si la corriente excede la tabla

def calcular_calibre_y_caida_tension(corriente_nominal, longitud, tension):
    # Tabla de conductores con sus características (amperaje y resistencia)
    tabla_conductores = {
        '14 AWG':   {'amperaje': 20,  'resistencia_ohm_por_km': 8.44},
        '12 AWG':   {'amperaje': 25,  'resistencia_ohm_por_km': 5.31},
        '10 AWG':   {'amperaje': 35,  'resistencia_ohm_por_km': 3.34},
        '8 AWG':    {'amperaje': 50,  'resistencia_ohm_por_km': 2.10},
        '6 AWG':    {'amperaje': 65,  'resistencia_ohm_por_km': 1.32},
        '4 AWG':    {'amperaje': 85,  'resistencia_ohm_por_km': 0.83},
        '2 AWG':    {'amperaje': 115, 'resistencia_ohm_por_km': 0.52},
        '1 AWG':    {'amperaje': 130, 'resistencia_ohm_por_km': 0.32},
        '1/0 AWG':  {'amperaje': 150, 'resistencia_ohm_por_km': 0.26},
        '2/0 AWG':  {'amperaje': 175, 'resistencia_ohm_por_km': 0.20},
        '3/0 AWG':  {'amperaje': 200, 'resistencia_ohm_por_km': 0.16},
        '4/0 AWG':  {'amperaje': 230, 'resistencia_ohm_por_km': 0.13},
        '250 kcmil':{'amperaje': 255, 'resistencia_ohm_por_km': 0.10},
        '300 kcmil':{'amperaje': 285, 'resistencia_ohm_por_km': 0.083},
        '350 kcmil':{'amperaje': 310, 'resistencia_ohm_por_km': 0.074},
        '400 kcmil':{'amperaje': 335, 'resistencia_ohm_por_km': 0.064},
        '500 kcmil':{'amperaje': 380, 'resistencia_ohm_por_km': 0.051},
        '600 kcmil':{'amperaje': 420, 'resistencia_ohm_por_km': 0.043},
        '750 kcmil':{'amperaje': 475, 'resistencia_ohm_por_km': 0.034},
        '1000 kcmil':{'amperaje': 545, 'resistencia_ohm_por_km': 0.027},
    }

    corriente_diseno = corriente_nominal * 1.25  # Incrementar corriente nominal en un 25% para diseño
    calibre_recomendado = None  # Inicializar calibre recomendado
    resistencia_seleccionada = None  # Inicializar resistencia seleccionada

    # Buscar el calibre adecuado en la tabla
    for calibre, datos in tabla_conductores.items():
        if datos['amperaje'] >= corriente_diseno:  # Verificar si el amperaje soporta la corriente de diseño
            calibre_recomendado = calibre
            resistencia_seleccionada = datos['resistencia_ohm_por_km']
            break

    excede_tabla = False  # Bandera para indicar si se excede la tabla
    if calibre_recomendado is None:  # Si no se encuentra un calibre adecuado
        excede_tabla = True
        ultimo = list(tabla_conductores.keys())[-1]  # Seleccionar el último calibre disponible
        calibre_recomendado = ultimo
        resistencia_seleccionada = tabla_conductores[ultimo]['resistencia_ohm_por_km']

    # Calcular la caída de tensión
    resistencia_por_metro = resistencia_seleccionada / 1000.0  # Convertir resistencia a ohmios por metro
    caida_tension_v = math.sqrt(3) * corriente_nominal * (longitud * resistencia_por_metro)  # Caída de tensión en voltios
    caida_tension_porcentaje = (caida_tension_v / tension) * 100 if tension != 0 else float("inf")  # Caída en porcentaje

    return calibre_recomendado, caida_tension_porcentaje, excede_tabla  # Retornar resultados
