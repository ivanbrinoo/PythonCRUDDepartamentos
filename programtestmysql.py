import pymysql

conexion = pymysql.connect(host='localhost', port=3307, user='root', password='mysql', database='hospital')
print("Conectado a MYSQL")
sql = "insert into DEPT values (19, 'ONCE', 'ONCE')"
cursor = conexion.cursor()
cursor.execute(sql)
registros = cursor.rowcount
print(f"Departamentos insertados: {registros}")
conexion.commit()
cursor.close()
sql = "select * from DEPT"
cursor = conexion.cursor()
cursor.execute(sql)
for row in cursor:
    print(f"{row[0]} - {row[1]} - {row[2]}")
cursor.close()
print("Fin del programa")