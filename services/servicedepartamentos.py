import oracledb
from models.departamento import Departamento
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

    def eliminarDepartamento(self, iddepartamento):
        sql = "delete from dept where dept_no=:id"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (iddepartamento, ))
        registros = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return registros

    def updateDepartamento(self, id, nuevonombre, nuevalocalidad):
        sql = "update dept set dnombre=:nom, loc=:loc where dept_no=:id"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (nuevonombre, nuevalocalidad, id, ))
        registros = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return registros

    def buscarDepartamento(self, iddepartamento):
        sql = "select * from dept where dept_no=:id"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (iddepartamento, ))
        row = cursor.fetchone()
        model = Departamento()
        model.numero = row[0]
        model.nombre = row[1]
        model.localidad = row[2]
        cursor.close()
        return model

    def mostrarTodosDepartamentos(self):
        sql = "select * from dept"
        cursor = self.conexion.cursor()
        cursor.execute(sql)
        lista = []
        for row in cursor:
            model = Departamento()
            model.numero = row[0]
            model.nombre = row[1]
            model.localidad = row[2]
            lista.append(model)
        cursor.close()
        return lista
