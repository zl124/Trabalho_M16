import mysql.connector

class Database:
    def __init__(self):
        self.host = "localhost"
        self.user = "root"
        self.password = ""
        self.database = "reciclagem"

        self.conn = mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password
        )
        self.cursor = self.conn.cursor()
        self.cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS {self.database} "
            "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
        )

        self.conn.database = self.database
        self.cursor = self.conn.cursor(dictionary=True)
        
        # Tabela de Pontos
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS pontos_recolha (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome VARCHAR(255) NOT NULL,
                morada TEXT NOT NULL,
                horario VARCHAR(100),
                tipo_recolha VARCHAR(100),
                link VARCHAR(255),
                latitude DECIMAL(10,6) NOT NULL,
                longitude DECIMAL(10,6) NOT NULL,
                imagem VARCHAR(255),
                created_by INT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Tabela de Usuários
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(255) NOT NULL UNIQUE,
                password VARCHAR(255) NOT NULL,
                role ENUM('admin', 'client') DEFAULT 'client',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()

    def add_ponto(self, nome, morada, horario, tipo_recolha, link, latitude, longitude, imagem=None, created_by=None):
        self.cursor.execute("""
            INSERT INTO pontos_recolha
            (nome, morada, horario, tipo_recolha, link, latitude, longitude, imagem, created_by)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (nome, morada, horario, tipo_recolha, link, latitude, longitude, imagem, created_by))
        self.conn.commit()

    def get_pontos(self):
        self.cursor.execute("SELECT * FROM pontos_recolha ORDER BY created_at DESC")
        return self.cursor.fetchall()
    
    def get_ponto_by_id(self, ponto_id):
        self.cursor.execute("SELECT * FROM pontos_recolha WHERE id = %s", (ponto_id,))
        return self.cursor.fetchone()

    def delete_ponto(self, ponto_id):
        self.cursor.execute("DELETE FROM pontos_recolha WHERE id = %s", (ponto_id,))
        self.conn.commit()

    # User Methods
    def create_user(self, name, email, password, role='client'):
        try:
            self.cursor.execute("""
                INSERT INTO users (name, email, password, role)
                VALUES (%s, %s, %s, %s)
            """, (name, email, password, role))
            self.conn.commit()
            return True
        except mysql.connector.IntegrityError:
            return False

    def get_user_by_email(self, email):
        self.cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        return self.cursor.fetchone()

    def get_user_by_id(self, user_id):
        self.cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        return self.cursor.fetchone()

    def close(self):
        self.cursor.close()
        self.conn.close()
