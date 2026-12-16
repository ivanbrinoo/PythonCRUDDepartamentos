import oracledb
class ServiceDepartamentos:
    def __init__(self):
        self.conexion = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")

    def insertarDepartamento(self, id, nombre, localidad):
        sql = "insert into dept values (:id, :nom, :loc)"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (id, nombre, localidad))
        registros = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return registros