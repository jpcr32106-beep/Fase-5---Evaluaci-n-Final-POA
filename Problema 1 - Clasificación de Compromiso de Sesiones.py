#  Problema 1 - Clasificación de Compromiso de Sesiones
#  Curso: Programación - Evaluación Final POA (Fase 5)
# Módulo (función) para clasificar el nivel de compromiso

def clasificar_compromiso(duracion, clics):
    """
    Clasifica el nivel de compromiso de una sesión de cliente.

    Parámetros:
        duracion (int/float) : Duración de la sesión en segundos.
        clics    (int)       : Número de eventos clic registrados.

    Retorna:
        str: 'Alto', 'Bajo' o 'Medio' según la lógica de negocio.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Ingreso de datos por teclado
print("=" * 52)
print("   REGISTRO DE SESIONES DE CLIENTES")
print("=" * 52)

NUM_SESIONES = 5
sesiones = []

for i in range(1, NUM_SESIONES + 1):
    print(f"\n--- Sesión {i} de {NUM_SESIONES} ---")
    id_cliente = input("  ID del cliente       : ").strip()
    duracion   = int(input("  Duración (segundos)  : "))
    clics      = int(input("  Eventos clics        : "))
    sesiones.append([id_cliente, duracion, clics])

# Generación del informe

print("\n")
print("=" * 52)
print("   INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
print("=" * 52)
print(f"{'ID Cliente':<14} {'Duración (s)':>12} {'Clics':>6}  {'Compromiso'}")
print("-" * 52)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion   = sesion[1]
    clics      = sesion[2]
    nivel      = clasificar_compromiso(duracion, clics)
    print(f"{id_cliente:<14} {duracion:>12} {clics:>6}  {nivel}")

print("=" * 52)
print(f"Total de sesiones analizadas: {len(sesiones)}")
print("=" * 52)
