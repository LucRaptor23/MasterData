import psycopg

try:
    conexion = psycopg.connect(
        host="localhost",
        dbname="MasterData",
        user="postgres",
        password="23092006",
        port=5432
    )

    cursor = conexion.cursor()

    print("Conexión establecida correctamente")

except Exception as error:
    print("Error al conectar:", error)