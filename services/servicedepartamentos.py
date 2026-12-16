import oracledb
from models.departamento import Departamento

class ServiceDepartamentos:
    def __init__(self):
        self.connection = oracledb.connect(user="system", password="oracle"
                , dsn="localhost/xe")
    
    def insertarDepartamento(self, id, nombre, localidad):
        sql = "insert into DEPT values (:id, :nom, :loc)"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id, nombre, localidad, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros
    
    def eliminarDepartamento(self, iddepartamento):
        sql = "delete from DEPT where DEPT_NO=:id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (iddepartamento, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def updateDepartamento(self, id, nuevonombre, nuevalocalidad):    
        sql = "update DEPT set DNOMBRE=:nom, LOC=:loc where DEPT_NO=:id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (nuevonombre, nuevalocalidad, id, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros
    
    def buscarDepartamento(self, iddepartamento):
        sql = "select * from DEPT where DEPT_NO=:id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (iddepartamento, ))
        #leemos la primera y unica fila
        row = cursor.fetchone()
        #debemos transformar nuestro row a model (departamento)
        #creamos nuestro modelo
        model = Departamento()
        model.numero = row[0]
        model.nombre = row[1]
        model.localidad = row[2]
        #cerramos el cursor
        cursor.close()
        return model
    
    def getDepartamentos(self):
        sql = "select * from DEPT"
        cursor = self.connection.cursor()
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