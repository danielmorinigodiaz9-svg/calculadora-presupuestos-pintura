 #Calculadora de presupuesto pinturas Daniel#
nombre_del_cliente = input("ingrese su nombre: ")
while True:
    try:
        ancho_de_pared = float(input("ingrese el ancho de la pared: "))
        if ancho_de_pared > 0:
            break

        print("el ancho de la pared debe ser mayor a 0, vuelva a intentarlo: ")

    except ValueError:
          print("debes introducir un numero valido") 

while True:
    try:
        alto_de_pared = float(input("ingrese el alto de la pared: "))
        if alto_de_pared > 0:
            break

        print("el alto de la pared debe ser mayor a 0, vuelva a intentarlo: ")

    except ValueError:
        print("debes introducir un numero valido")    

while True:
    try:    
        precio_m2 = float(input("ingrese el precio por m2: "))
        if precio_m2 > 0:
            break

        print("el precio por m2 debe ser mayor a 0, vuelva a intentarlo: ")

    except ValueError:
        print("debes introducir un numero valido")    

while True:
    try:        
        numero_manos = int(input("ingrese cantidad de manos a aplicar: "))
        if numero_manos > 0:
            break

        print("la cantidad de manos a aplicar debe ser mayor a 0, vuelva intentarlo ")

    except ValueError:
        print("debes introducir un numero valido") 

while True:
    try:
        rendimiento_pintura = float(input("Ingrese el rendimiento de la pintura (m²/L por mano): "))
        if rendimiento_pintura > 0:
            break

        print("el rendimiento de la pintura (m²/L por mano) debe ser mayor a 0, vuelva a intentarlo: ")

    except ValueError:
        print("debes introducir un numero valido") 

while True:
    try:            
        precio_litro = float(input("ingrese el precio por litro de la pintura: "))
        if precio_litro >= 0:
            break

        print("el precio por litro de la pintura no puede ser negativo, vuelva a intentarlo: ")
     
    except ValueError:
        print("debes introducir un numero Valido")

while True:
    try:   
        porcentaje_desperdicio = float(input("ingrese el porcentaje de desperdicio: "))
        if porcentaje_desperdicio > 0:
            break

        print("el porcentaje de desperdicio debe ser mayor a 0, vuelva a intentarlo:")

    except ValueError:
        print("debes introducir un numero valido")

while True:
    try:
        horas_trabajo = float(input("Ingrese horas necesarias para ajecutar el trabajo: "))
        if horas_trabajo > 0:
            break

        print("las horas necesarias para ejecutar el trabajo debe ser mayor a 0; vuelva a intentarlo:")

    except ValueError:
        print("debes introducir un numero valido")

while True:
    try:         
        coste_horas = float(input("ingrese coste de cada hora de trabajo: "))
        if coste_horas >= 0:
            break

        print("el coste de cada hora de trabajo no puede ser negativo, vuelva a intentarlo: ")

    except ValueError:
        print("debes introducir un numero valido")    

while True:
    try:
        porcentaje_iva = float(input("ingrese porcentaja de IVA aplicable: "))
        if porcentaje_iva >= 0:
            break

        print("el porcentaje de IVA aplicable no puede ser negativo, vuelva a intentarlo")

    except ValueError:
        print("debes introducir un numero valido")

superficie_total = ancho_de_pared * alto_de_pared
importe_presupuesto = precio_m2 * superficie_total
superficie_acumulada = superficie_total * numero_manos
litros_necesarios = superficie_acumulada / rendimiento_pintura
coste_pintura = litros_necesarios * precio_litro
pintura_adicional = (porcentaje_desperdicio / 100) * litros_necesarios
pintura_total = litros_necesarios + pintura_adicional
coste_ajustado = pintura_total * precio_litro
coste_mano_obra = horas_trabajo * coste_horas
coste_total = coste_ajustado + coste_mano_obra
beneficio_estimado = importe_presupuesto  - coste_total
importe_iva = importe_presupuesto* (porcentaje_iva/100)
presupuesto_final = importe_presupuesto + importe_iva
print("======PINTURAS DANIEL======")
print("Cliente: ",nombre_del_cliente)
print(f"Superficie: {superficie_total:.2f} m2" )
print(f"Presupuesto: {importe_presupuesto:.2f} €")
print("-------MATERIALES--------")
print("numero de manos: ",numero_manos)
print(f"superficie acumulada: {superficie_acumulada:.2f} m2")
print(f"pintura necesaria: {litros_necesarios:.2f} L")
print(f"coste de pintura: {coste_pintura:.2f} €")
print("---------DATOS DE AJUSTE---------")
print(f"Porcentaje de desperdicio: {porcentaje_desperdicio:.2f} %")
print(f"Pintura adicional: {pintura_adicional:.2f} L")
print(f"Pintura total: {pintura_total:.2f} L")
print(f"Coste ajustado: {coste_ajustado:.2f} €")
print("=====COSTE DE EJECUCION=====")
print(f"Materiales: {coste_ajustado:.2f} €")
print(f"Mano de obra: {coste_mano_obra:.2f} €")
print(f"coste total: {coste_total:.2f} €")
print(f"Beneficio estimado: {beneficio_estimado:.2f} €")
print("=====PRESUPUESTO FINAL=====")
print(f"Base imponible: {importe_presupuesto:.2f} €")
print(f"IVA ({porcentaje_iva:.2f}%): {importe_iva:.2f} €")
print(f"Total cliente: {presupuesto_final:.2f} €")
print("=====DIAGNOSTICO DEL PRESUPUESTO=====")
if beneficio_estimado >= 50:
    print("El trabajo es rentable")
elif beneficio_estimado < 0:
    print("El trabajo genera perdidas")
elif beneficio_estimado == 0:
    print("El trabajo no genera beneficios ni perdidas")
else:
    print("Advertencia: baja rentabilidad")       

print("Roma no se construyo en 2 dias, Habra dias buenos y dias malos, pero se que puedo hacerlo")