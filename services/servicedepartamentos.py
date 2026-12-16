import oracledb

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
    