cotizacionValidar = False
sociosVip= 0
socioRegular=0
montoTotalCotizado = 0

while cotizacionValidar == False:
    try:
        cotizacionesRealizadas = int(input("Ingrese cantidad de cotizaciones: "))
        if cotizacionesRealizadas <= 0:
            print("¡Error! Ingrese un número entero positivo.")
        else:
            cotizacionValidar = True
    except:
        print("¡Error! Ingrese un número entero positivo.")

for cotizacion in range (cotizacionesRealizadas):
    print(f"--- Cotización {cotizacion +1} ---")
    codigoSocioValidar = False
    planValidar = False
    mesesValidar = False
    
    while codigoSocioValidar == False:
        codigoSocio = input("Ingrese código del socio: ")
        tieneNumero = False

        for numero in codigoSocio:
            if numero in "0123456789":
                tieneNumero = True

        if tieneNumero == False or len(codigoSocio) < 6 or " " in codigoSocio:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")
        else:
            codigoSocioValidar = True

    while planValidar == False:
        
        plan = input("Ingrese plan (A, B o C): ").upper()
        if plan == "A" or plan == "B" or plan == "C":
            planValidar = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")
    
    while mesesValidar == False:
        try:
            meses = int(input("Ingrese meses a contratar (1 a 12): "))
            if meses < 1 or meses > 12:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
            else:
                mesesValidar = True
        except:
            print("¡Error! Ingrese un número entero entre 1 y 12.")
    
    planA= 40000
    planB= 32000 
    planC= 25000
    subtotalA = planA * meses
    subtotalB = planB * meses
    subtotalC = planC * meses

    if meses >=6 and (plan == "A" or plan =="B"):
        if plan == "A":
            descuento = 20
            totalPago = subtotalA - (subtotalA * descuento//100)
        else:
            descuento = 20
            totalPago = subtotalB - (subtotalB * descuento//100)
            totalPago += 10000
    elif meses >=6 and plan == "C":
        descuento = 12
        totalPago = subtotalC - (subtotalC * descuento//100)
        totalPago += 10000
    elif meses >= 3 and meses < 6 and (plan == "A" or plan == "B"):
        if plan == "A":
            descuento = 10
            totalPago = subtotalA - (subtotalA * descuento//100)
        else:
            descuento = 10
            totalPago = subtotalB - (subtotalB * descuento//100)
            totalPago += 10000
    elif meses >= 3 and meses < 6 and plan == "C":
        descuento = 5
        totalPago = subtotalC - (subtotalC * descuento//100)
        totalPago += 10000
    elif meses < 3 and (plan == "A" or plan == "B" or plan == "C"):
        if plan == "A":
            totalPago = subtotalA
        if plan == "B":
            totalPago = subtotalB
            totalPago += 10000
        if plan == "C":
            totalPago = subtotalC
            totalPago += 10000

    if totalPago >=150000:
        socio = "VIP"
        sociosVip += 1
    else:
        socio = "Regular"
        socioRegular += 1
     
    print(f"Total a pagar: ${totalPago} - Socio {socio}")
    montoTotalCotizado += totalPago 

print(f"=== RESUMEN DE COTIZACIONES ===")
print(f"Socios VIP: {sociosVip}")  
print(f"Socios regulares: {socioRegular}")
print(f"Monto total cotizado: ${montoTotalCotizado}")


