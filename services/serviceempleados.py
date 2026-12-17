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

    def buscarEmpleado(self, idempleado):
        sql = "select * from emp where EMP_NO=:id"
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
        sql = "select * from emp where DEPT_NO=:id"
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
        sql = "update emp set SALARIO = SALARIO + :inc where UPPER(OFICIO) = UPPER(:oficio)"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (incremento, oficio, ))
        registros = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return registros

    def getEmpleadosOficio(self, oficio):
        sql = "select * from emp where UPPER(OFICIO)=UPPER(:oficio)"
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
