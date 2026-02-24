nombre = input("ingresar nombre del cleinte: ")
precio_producto = float (input("ingresar precio del producto: "))
cantidad_productos = float(input("ingresar cantidad de productos: "))

es_vip = bool (input("el cliente es vip? True/False: "))
descuento = 0.10
subtotal = cantidad_productos * precio_producto

if(es_vip):
    total = (subtotal-(subtotal*descuento))
else: 
    total = subtotal
print (f"su nombre es {nombre}")
print ("alo")
    




