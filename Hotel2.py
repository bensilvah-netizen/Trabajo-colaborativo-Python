reservas = []

def calcular_total(noches, valor_noche):
    return noches * valor_noche


def calcular_categoria(total):
    if total < 200000:
        return "Económica"
    elif total <= 500000:
        return "Estándar"
    else:
        return "Premium"


def validar_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        else:
            print("No puede estar vacío.")


def validar_numero(mensaje):
    while True:
        try:
            num = int(input(mensaje))
            if num > 0:
                return num
            else:
                print("Debe ser mayor a 0.")
        except:
            print("Debe ingresar un número válido.")


def buscar_reserva(codigo):
    for i in range(len(reservas)):
        if reservas[i]["codigo"] == codigo:
            return i
    return -1

def registrar():
    codigo = validar_texto("Código: ")
    
    if buscar_reserva(codigo) != -1:
        print("El código ya existe.")
        return
    
    nombre = validar_texto("Nombre: ")
    noches = validar_numero("Noches: ")
    valor_noche = validar_numero("Valor por noche: ")

    total = calcular_total(noches, valor_noche)
    categoria = calcular_categoria(total)

    reserva = {
        "codigo": codigo,
        "nombre": nombre,
        "noches": noches,
        "valor_noche": valor_noche,
        "total": total,
        "categoria": categoria
    }

    reservas.append(reserva)
    print("Reserva registrada con éxito.")

def buscar():
    codigo = input("Ingrese código: ")
    pos = buscar_reserva(codigo)

    if pos != -1:
        print(reservas[pos])
    else:
        print("No existe la reserva.")


def actualizar():
    codigo = input("Ingrese código: ")
    pos = buscar_reserva(codigo)

    if pos != -1:
        nombre = validar_texto("Nuevo nombre: ")
        noches = validar_numero("Nuevas noches: ")
        valor_noche = validar_numero("Nuevo valor por noche: ")

        total = calcular_total(noches, valor_noche)
        categoria = calcular_categoria(total)

        reservas[pos]["nombre"] = nombre
        reservas[pos]["noches"] = noches
        reservas[pos]["valor_noche"] = valor_noche
        reservas[pos]["total"] = total
        reservas[pos]["categoria"] = categoria

        print("Reserva actualizada.")
    else:
        print("No existe la reserva.")


def eliminar():
    codigo = input("Ingrese código: ")
    pos = buscar_reserva(codigo)

    if pos != -1:
        reservas.pop(pos)
        print("Reserva eliminada.")
    else:
        print("No existe la reserva.")


def mostrar():
    if len(reservas) == 0:
        print("No hay reservas.")
    else:
        for r in reservas:
            print(r)


def estadisticas():
    if len(reservas) == 0:
        print("No hay datos.")
        return

    total_reservas = len(reservas)
    ingresos = 0
    mayor = reservas[0]

    for r in reservas:
        ingresos += r["total"]
        if r["total"] > mayor["total"]:
            mayor = r

    promedio = ingresos / total_reservas

    print("Total reservas:", total_reservas)
    print("Ingresos totales:", ingresos)
    print("Mayor reserva:", mayor)
    print("Promedio:", promedio)


while True:
    try:
        opcion = int(input("""
1. Registrar reserva
2. Buscar reserva
3. Actualizar reserva
4. Eliminar reserva
5. Mostrar reservas
6. Estadísticas
7. Salir
"""))

        if opcion == 1:
            registrar()
        elif opcion == 2:
            buscar()
        elif opcion == 3:
            actualizar()
        elif opcion == 4:
            eliminar()
        elif opcion == 5:
            mostrar()
        elif opcion == 6:
            estadisticas()
        elif opcion == 7:
            print("Adiós.")
            break
        else:
            print("Opción inválida.")

    except:
        print("Debe ingresar un número.")