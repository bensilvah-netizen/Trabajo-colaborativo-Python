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

