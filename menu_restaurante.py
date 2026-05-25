# Sistema de promoción para menú de restaurante

# Matriz del menú: [nombre, categoría, precio base]
menu = [
    ["Hamburguesa", "Comidas", 18000],
    ["Gaseosa", "Bebidas", 5000],
    ["Jugo natural", "Bebidas", 12000],
    ["Pizza personal", "Comidas", 22000],
    ["Malteada", "Bebidas", 15000]
]

# Datos de la promoción
categoria_objetivo = "Bebidas"
umbral_precio = 10000
descuento = 0.15

print("MENÚ CON PROMOCIÓN")
print("--------------------------")

# Recorrer cada producto de la matriz
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Verificar si cumple las condiciones
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    # Mostrar resultado
    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base: $", precio_base)
    print("Precio final: $", int(precio_final))
    print("--------------------------")