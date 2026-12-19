 #Calculadora de presupuesto pinturas Daniel#
nombre_del_cliente = input("ingrese su nombre: ")
ancho_de_pared = float(input("ingrese el ancho de la pared: "))
alto_de_pared = float(input("ingrese el alto de la pared: "))
precio_m2 = float(input("ingrese el precio por m2: "))
numero_manos = int(input("ingrese cantidad de manos a aplicar: "))
rendimiento_pintura = float(input("Ingrese el rendimiento de la pintura (m²/L por mano): "))
precio_litro = float(input("ingrese el precio por litro de la pintura: "))
porcentaje_desperdicio = float(input("ingrese el porcentaje de desperdicio: "))
horas_trabajo = float(input("Ingrese horas necesarias para ajecutar el trabajo: "))
coste_horas = float(input("ingrese coste de cada hora de trabajo: "))
porcentaje_iva = float(input("ingrese porcentaja de IVA aplicable: "))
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