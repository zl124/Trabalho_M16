import mysql.connector

class Database:
    def __init__(self):
        self.config = {
            "host": "localhost",
            "user": "root",
            "password": "",
            "database": "geo_db"
        }

    def connect(self):
        return mysql.connector.connect(**self.config)

    def get_pontos(self):
        conn = self.connect()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM locais")
        pontos = cursor.fetchall()

        cursor.close()
        conn.close()
        return pontos

    def add_ponto(self, nome, morada, horario, tipo_recolha, link, latitude, longitude, imagem):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO locais
            (descricao, morada, latitude, longitude)
            VALUES (%s, %s, %s, %s)
        """, (nome, morada, latitude, longitude))

        conn.commit()
        cursor.close()
        conn.close()
