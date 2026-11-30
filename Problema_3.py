# Nombre: Oskarina Herrera Palmera
# Grupo: 213022_29
# Programa: Ingenieria en Inteligencia Artificial y Ciencia de Datos
# Codigo fuente: Problema 3
# Autoria propia
# programa para el control de inventario y reabastecimiento

inventario = [ [101, "Cuadernos", 5, 20], [102, "Lapices", 30, 15], [103, "Borradores", 3, 10], [104, "Reglas", 8, 12], [105, "Marcadores", 25, 20]]


def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_solicitar = stock_minimo - stock_actual
    else:
        cantidad_solicitar = 0

    return cantidad_solicitar 


print("REPORTE DE REABASTECIMIENTO")
print("--------------------------------")

for articulo in inventario:
    codigo = articulo [0]
    nombre = articulo [1]
    stock_actual = articulo [2]
    stock_minimo = articulo [3]

    cantidad = calcular_reabastecimiento(stock_actual, stock_minimo)

    print("Articulo:", nombre)
    print("cantidad a solicionar:", cantidad)

print("--------------------------------")