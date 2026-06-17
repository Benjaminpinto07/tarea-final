reservas = []

def mostrar_menu():
    print("""=== MENÚ PRINCIPAL ===
1. Registrar reserva
2. Buscar reserva
3. Eliminar reserva
4. Actualizar confirmaciones
5. Mostrar reservas
6. Salir""")

def leer_opcion():
    while True:
        try:
            opc = int(input("Opción (1-6): "))
            if 1 <= opc <= 6:
                return opc
            print("Error: opción entre 1 y 6")
        except:
            print("Error: ingrese número")

def validar_codigo_reserva(valor):
    if valor.startswith("R") and len(valor) == 7 and " " not in valor:
        for r in reservas:
            if r["codigo_reserva"] == valor:
                return False, "Código ya existe"
        return True, 
    return False, "Formato incorrecto"

def validar_nombre_solicitante(valor):
    if len(valor) >= 5:
        for c in valor:
            if c.isdigit():
                return False, "No puede tener números"
        return True, 
    return False, "Mínimo 5 caracteres"

def validar_tipo_sala(valor):
    if valor in ("P", "M", "G"):
        return True, 
    return False, "Debe ser P, M o G"

def validar_cantidad_personas(valor):
    try:
        personas = int(valor)
        if 2 <= personas <= 20:
            return True, 
        return False, "Entre 2 y 20"
    except:
        return False, "Debe ser número"

def validar_horas_reserva(valor):
    try:
        horas = int(valor)
        if 1 <= horas <= 8:
            return True, 
        return False, "Entre 1 y 8"
    except:
        return False, "Debe ser número"

def agregar_reserva(reservas):
    print("\n--- REGISTRAR RESERVA ---")
    
    while True:
        cod = input("Código (R+6 dígitos): ").strip()
        valido, msg = validar_codigo_reserva(cod)
        if valido:
            break
        print(f"Error: {msg}")
    
    while True:
        nom = input("Nombre solicitante: ").strip()
        valido, msg = validar_nombre_solicitante(nom)
        if valido:
            break
        print(f"Error: {msg}")
    
    while True:
        tipo = input("Tipo sala (P/M/G): ").strip().upper()
        valido, msg = validar_tipo_sala(tipo)
        if valido:
            break
        print(f"Error: {msg}")
    
    while True:
        cant = input("Personas (2-20): ").strip()
        valido, msg = validar_cantidad_personas(cant)
        if valido:
            cant = int(cant)
            break
        print(f"Error: {msg}")
    
    while True:
        horas = input("Horas (1-8): ").strip()
        valido, msg = validar_horas_reserva(horas)
        if valido:
            horas = int(horas)
            break
        print(f"Error: {msg}")
    
    reservas.append({
        "codigo_reserva": cod,
        "nombre_solicitante": nom,
        "tipo_sala": tipo,
        "cantidad_personas": cant,
        "horas_reserva": horas,
        "confirmada": False
    })
    print("Reserva registrada")

def buscar_reserva(reservas, codigo_reserva):
    for i, r in enumerate(reservas):
        if r["codigo_reserva"] == codigo_reserva:
            return i
    return -1

def eliminar_reserva(reservas, codigo_reserva):
    pos = buscar_reserva(reservas, codigo_reserva)
    if pos != -1:
        reservas.pop(pos)
        print(f"Reserva {codigo_reserva} eliminada")
        return True
    print(f"Reserva {codigo_reserva} no encontrada")
    return False

def actualizar_confirmaciones(reservas):
    for r in reservas:
        r["confirmada"] = r["cantidad_personas"] >= 10
    print("Confirmaciones actualizadas")

def mostrar_reservas(reservas):
    if not reservas:
        print("\nNo hay reservas")
        return
    print("\n" + "="*60)
    for i, r in enumerate(reservas, 1):
        print(f"\nReserva {i}:")
        print(f"  Código: {r['codigo_reserva']}")
        print(f"  Solicitante: {r['nombre_solicitante']}")
        print(f"  Tipo sala: {r['tipo_sala']}")
        print(f"  Personas: {r['cantidad_personas']}")
        print(f"  Horas: {r['horas_reserva']}")
        print(f"  Confirmada: {'Sí' if r['confirmada'] else 'No'}")
    print("="*60)

# Menú principal
while True:
    mostrar_menu()
    opcion = leer_opcion()
    
    if opcion == 1:
        agregar_reserva(reservas)
    elif opcion == 2:
        print("\n--- BUSCAR RESERVA ---")
        cod = input("Código a buscar: ").strip()
        pos = buscar_reserva(reservas, cod)
        if pos != -1:
            print(f"Encontrada en posición {pos}")
            r = reservas[pos]
            print(f"  Código: {r['codigo_reserva']}")
            print(f"  Solicitante: {r['nombre_solicitante']}")
            print(f"  Tipo sala: {r['tipo_sala']}")
            print(f"  Personas: {r['cantidad_personas']}")
            print(f"  Horas: {r['horas_reserva']}")
            print(f"  Confirmada: {'Sí' if r['confirmada'] else 'No'}")
        else:
            print(f"No encontrada")
    elif opcion == 3:
        print("\n--- ELIMINAR RESERVA ---")
        cod = input("Código a eliminar: ").strip()
        eliminar_reserva(reservas, cod)
    elif opcion == 4:
        print("\n--- ACTUALIZAR CONFIRMACIONES ---")
        actualizar_confirmaciones(reservas)
    elif opcion == 5:
        mostrar_reservas(reservas)
    elif opcion == 6:
        print("\n¡Hasta luego!")
        break