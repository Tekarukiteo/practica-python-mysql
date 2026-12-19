import mysql.connector
from config import DB_CONFIG

conexion = mysql.connector.connect(**DB_CONFIG)
cursor = conexion.cursor()

consulta = """
SELECT c.id, c.modulo, c.titulo, e.plataforma, e.entorno, e.version_app, e.estado
FROM casos_prueba c
JOIN ejecuciones e ON c.id = e.caso_id
"""
cursor.execute(consulta)

for fila in cursor.fetchall():
    print(fila)

cursor.close()
conexion.close()