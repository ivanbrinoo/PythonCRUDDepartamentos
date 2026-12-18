import pymysql
from models.empleado import Empleado
class ServiceEmpleados:
    def __init__(self):
        self.conexion = pymysql.connect(user='root' , password='mysql', host='localhost', port=3307, database='hospital')

    def mostrarEmpleados(self):
        sql = "select * from EMP"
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

    def buscarEmpleado(self, idempleado):
        sql = "select * from EMP where EMP_NO=%s"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (idempleado, ))
        fila = cursor.fetchone()
        emp = Empleado()
        emp.idempleado = fila[0]
        emp.apellido = fila[1]
        emp.oficio = fila[2]
        emp.salario = fila[5]
        emp.departamento = fila[7]
        cursor.close()
        return emp

    def getEmpleadosDepartamento(self, iddepartamento):
        sql = "select * from EMP where DEPT_NO=%s"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (iddepartamento, ))
        lista = []
        for fila in cursor:
            emp = Empleado()
            emp.idempleado = fila[0]
            emp.apellido = fila[1]
            emp.oficio = fila[2]
            emp.salario = fila[5]
            emp.departamento = fila[7]
            lista.append(emp)
        cursor.close()
        return lista

    def incrementarSalario(self, oficio, incremento):
        sql = "update EMP set SALARIO = SALARIO + %s where UPPER(OFICIO) = UPPER(%s)"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (incremento, oficio, ))
        registros = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return registros

    def getEmpleadosOficio(self, oficio):
        sql = "select * from EMP where UPPER(OFICIO)=UPPER(%s)"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (oficio, ))
        lista = []
        for fila in cursor:
            emp = Empleado()
            emp.idempleado = fila[0]
            emp.apellido = fila[1]
            emp.oficio = fila[2]
            emp.salario = fila[5]
            emp.departamento = fila[7]
            lista.append(emp)
        cursor.close()
        return lista
