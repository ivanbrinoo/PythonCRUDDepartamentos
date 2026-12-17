import oracledb
from models.empleado import Empleado
class ServiceEmpleados:
    def __init__(self):
        self.conexion = oracledb.connect(user="system" , password="oracle", dsn="localhost/xe")

    def mostrarEmpleados(self):
        sql = "select * from emp"
        cursor = self.conexion.cursor()
        cursor.execute(sql)
        lista = []
        for fila in cursor:
            emp = Empleado()
            emp.idempleado = fila[0]
            emp.apellido = fila[1]
            emp.oficio = fila [2]
            emp.salario = fila[5]
            emp.departamento = fila[7]
            lista.append(emp)
        cursor.close()
        return lista
