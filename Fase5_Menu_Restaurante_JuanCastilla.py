# Nombre del estudiante: Juan Carlos Castilla
# Grupo: 213022_351
# Programa: Ingeniería de Sistemas
# Código Fuente: Autoría propia
# Problema 2: Menu Restaturante

# ============================================
# SISTEMA DE PROMOCIONES PARA MENÚ RESTAURANTE
# ============================================

# Matriz del menú del restaurante:
# Orden de la matriz: [Nombre del Producto, Categoría, Precio Base]

menu_restaurante = [
    ["Hamburguesa Clásica", "Comida Rápida", 18000],
    ["Perro Clásico", "HotDogs", 19000],
    ["Pizza Hawaiana", "Comida Rápida", 32000],
    ["Ensalada Agridulce", "Saludable", 15000],
    ["Salmón en salsa", "Mariscos", 45000],
    ["Lasaña Mixta", "Italiana", 28000],
    ["Tacos Mexicanos", "Mexicana", 22000]
]

# ============================================
# FUNCIÓN PARA CALCULAR PRECIO FINAL
# ============================================

# Esta función aplica un descuento del 15% a los productos que cumplen con las condiciones de 
# promoción y si el precio base es mayor al umbral definido. De lo contrario, devuelve el precio base sin cambios.


def calcular_precio_final(categoria, precio_base,categoria_objetivo, umbral_precio):

    if categoria in categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
        
    return precio_final


# ============================================
# VARIABLES DE PROMOCIÓN
# ============================================

categoria_objetivo = ("Saludable", "Italiana", "Mariscos")
umbral_precio = 10000


# ============================================
# MOSTRAR RESULTADOS
# ============================================

print("======================================")
print(" MENÚ DEL RESTAURANTE CON PROMOCIONES ")
print("======================================\n")

for producto in menu_restaurante:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Llamado al módulo (función)
    precio_final = calcular_precio_final(
        categoria,
        precio_base,
        categoria_objetivo,
        umbral_precio
    )

    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base:,.0f}")
    print(f"Precio Final: ${precio_final:,.0f}")
    print("--------------------------------------")