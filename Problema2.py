# MATRIZ con los productos: [Nombre, Categoría, Precio Base]
menu = [
    ["Hamburguesa", "Comida Rápida", 18000],
    ["Pizza Napolitana", "Italiana", 25000],
    ["Ensalada César", "Saludable", 12000],
    ["Sándwich de Pollo", "Comida Rápida", 9500],
    ["Pasta Carbonara", "Italiana", 22000],
    ["Jugo Natural", "Bebidas", 6000]
]

# PARÁMETROS DE LA PROMOCIÓN
categoria_objetivo = "Comida Rápida"  # Categoría que tiene descuento
umbral = 10000                        # Precio mínimo para aplicar
descuento = 0.15                      # 15% de descuento

# FUNCIÓN / MÓDULO para calcular precio final
def calcular_precio_final(precio_base, categoria):
    # Si cumple AMBAS condiciones: categoría correcta Y precio mayor al umbral
    if categoria == categoria_objetivo and precio_base > umbral:
        final = precio_base * (1 - descuento)
    else:
        # Si no cumple, precio queda igual
        final = precio_base
    return round(final, 2)  # Redondear a 2 decimales

# SALIDA: Mostrar todo en pantalla
print("=" * 50)
print("📋 MENÚ RESTAURANTE - PROMOCIÓN")
print("=" * 50)
print(f"{'PRODUCTO':<20} | {'PRECIO BASE':>12} | {'PRECIO FINAL':>12}")
print("-" * 50)

# RECORRER CADA PRODUCTO DE LA MATRIZ
for producto in menu:
    nombre, cat, precio = producto
    precio_final = calcular_precio_final(precio, cat)
    print(f"{nombre:<20} | ${precio:>11,.2f} | ${precio_final:>11,.2f}")

print("=" * 50)