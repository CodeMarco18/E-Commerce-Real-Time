import csv

FILENAME = "data/productos_estres.csv"
CANTIDAD_FILAS = 50 

header = ['id', 'nombre', 'precio', 'stock']

with open(FILENAME, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(header)
    for i in range(1, CANTIDAD_FILAS + 1):

        writer.writerow([f"PROD_{i:03}", f"Producto_{i}", 100, 10])

print(f"✅ Archivo {FILENAME} generado con {CANTIDAD_FILAS} filas.")