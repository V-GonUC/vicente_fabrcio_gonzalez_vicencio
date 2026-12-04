def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Registrar socio")
    print("2. Buscar socio")
    print("3. Eliminar socio")
    print("4. Actualizar socios VIP")
    print("5. Mostrar socios")
    print("6. Salir")
    print("=====================================")


def leerOpcion():
    opcionValidar = False
    while opcionValidar == False:
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion < 1 or opcion > 6:
                print("¡Opción inválida! Ingrese un número entre 1 y 6.")
            else:
                opcionValidar = True
        except:
            print("¡Opción inválida! Ingrese un número entre 1 y 6.")
    return opcion


def validarCodigo(codigo):
    tieneNumero = False

    for caracter in codigo:
        if caracter in "0123456789":
            tieneNumero = True

    if tieneNumero == False or len(codigo) < 6 or " " in codigo:
        return False
    else:
        return True


def validarNombre(nombre):
    if nombre.strip() == "":
        return False
    else:
        return True


def validarPlan(plan):
    if plan.upper() == "A" or plan.upper() == "B" or plan.upper() == "C":
        return True
    else:
        return False


def validarMeses(meses):
    if meses < 1 or meses > 12:
        return False
    else:
        return True


def calcularTotal(plan, meses):
    if plan == "A":
        valorMensual = 40000
        matricula = 0
    elif plan == "B":
        valorMensual = 32000
        matricula = 10000
    else:
        valorMensual = 25000
        matricula = 10000

    subtotal = valorMensual * meses

    if meses >= 6:
        if plan == "C":
            porcentaje = 12
        else:
            porcentaje = 20
    elif meses >= 3:
        if plan == "C":
            porcentaje = 5
        else:
            porcentaje = 10
    else:
        porcentaje = 0

    descuento = subtotal * porcentaje // 100
    total = subtotal - descuento + matricula
    return total


def buscarSocio(lista, codigo):
    for posicion in range(len(lista)):
        if lista[posicion]["codigo"].lower() == codigo.lower():
            return posicion
    return -1


def registrarSocio(lista):
    codigoSocioValidar = False
    while codigoSocioValidar == False:
        codigo = input("Ingrese código del socio: ")
        if validarCodigo(codigo) == False:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")
        else:
            codigoSocioValidar = True

    if buscarSocio(lista, codigo) != -1:
        print(f"El código '{codigo}' ya se encuentra registrado.")
        return

    nombreValidar = False
    while nombreValidar == False:
        nombre = input("Ingrese nombre del socio: ")
        if validarNombre(nombre) == False:
            print("¡Nombre inválido! No puede estar vacío.")
        else:
            nombreValidar = True

    planValidar = False
    while planValidar == False:
        plan = input("Ingrese plan (A, B o C): ").upper()
        if validarPlan(plan) == False:
            print("¡Plan inválido! Ingrese A, B o C.")
        else:
            planValidar = True

    mesesValidar = False
    while mesesValidar == False:
        try:
            meses = int(input("Ingrese meses a contratar (1 a 12): "))
            if validarMeses(meses) == False:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
            else:
                mesesValidar = True
        except:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    total = calcularTotal(plan, meses)
    socio = {
        "codigo": codigo,
        "nombre": nombre,
        "plan": plan,
        "meses": meses,
        "total": total,
        "vip": False
    }
    lista.append(socio)
    print(f"Socio registrado con éxito. Total a pagar: ${total}")


def actualizarVip(lista):
    for socio in lista:
        if socio["total"] >= 150000:
            socio["vip"] = True
        else:
            socio["vip"] = False


def mostrarSocios(lista):
    actualizarVip(lista)
    if len(lista) == 0:
        print("No hay socios registrados.")
    else:
        print("=== LISTA DE SOCIOS ===")
        for socio in lista:
            print(f"Código: {socio['codigo']}")
            print(f"Nombre: {socio['nombre']}")
            print(f"Plan: {socio['plan']}")
            print(f"Meses: {socio['meses']}")
            print(f"Total pagado: ${socio['total']}")
            if socio["vip"]:
                print("Estado: VIP")
            else:
                print("Estado: REGULAR")
            print("*" * 40)


listaSocios = []
opcionElegida = 0

print("¡Bienvenido al sistema de gestión de socios del Centro Deportivo Activa!")

while opcionElegida != 6:
    mostrarMenu()
    opcionElegida = leerOpcion()

    if opcionElegida == 1:
        registrarSocio(listaSocios)

    elif opcionElegida == 2:
        codigoBuscado = input("Ingrese código a buscar: ")
        posicionSocio = buscarSocio(listaSocios, codigoBuscado)
        if posicionSocio != -1:
            socioEncontrado = listaSocios[posicionSocio]
            print(f"Socio encontrado en la posición {posicionSocio}:")
            print(f"Código: {socioEncontrado['codigo']} | Nombre: {socioEncontrado['nombre']} | Plan: {socioEncontrado['plan']} | Meses: {socioEncontrado['meses']} | Total: ${socioEncontrado['total']}")
        else:
            print(f"El socio con código '{codigoBuscado}' no se encuentra registrado.")

    elif opcionElegida == 3:
        codigoEliminar = input("Ingrese código del socio a eliminar: ")
        posicionSocio = buscarSocio(listaSocios, codigoEliminar)
        if posicionSocio != -1:
            listaSocios.pop(posicionSocio)
            print("Socio eliminado correctamente.")
        else:
            print(f"El socio con código '{codigoEliminar}' no se encuentra registrado.")

    elif opcionElegida == 4:
        actualizarVip(listaSocios)
        print("Estado VIP actualizado.")

    elif opcionElegida == 5:
        mostrarSocios(listaSocios)

print("¡Gracias por preferir el Centro Deportivo Activa. Vuelva pronto!")