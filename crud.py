from conexion import conexion, cursor

def insertar(nombre, marca, tipo, ip, estado, precio, stock):

    sql = """
    INSERT INTO dispositivos
    (nombre,marca,tipo,ip,estado,precio,stock)
    VALUES(%s,%s,%s,%s,%s,%s,%s)
    """

    valores = (nombre,marca,tipo,ip,estado,precio,stock)
    

    cursor.execute(sql, valores)

    conexion.commit()

    print("Dispositivo registrado correctamente")

def consultar():
    sql= "SELECT * FROM dispositivos"
    ##ejecuta el select##
    cursor.execute(sql)
    ##Trae todas las filas##
    datos=cursor.fetchall()
    ##para devolver los datos a main##
    return datos

def eliminar(id_dispositivos):
    sql = "DELETE FROM dispositivos WHERE id_dispositivos = %s"
    valor = (id_dispositivos,)
    cursor.execute(sql, valor)
    conexion.commit()
    print("Dispositivo eliminado correctamente")  

def actualizar(id_dispositivos, nombre, marca, tipo, ip, estado, precio, stock):
    sql = """
    UPDATE dispositivos
    SET nombre=%s, marca=%s, tipo=%s, ip=%s, estado=%s, precio=%s, stock=%s
    WHERE id_dispositivos=%s
    """
    valores = (nombre, marca, tipo, ip, estado, precio, stock, id_dispositivos)
    cursor.execute(sql, valores)
    conexion.commit()
    print("Dispositivo actualizado correctamente")
