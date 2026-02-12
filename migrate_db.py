import mysql.connector

def migrate_db():
    print("Tentando conectar ao banco de dados...")
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="reciclagem"
        )
        cursor = conn.cursor()
        print("Conexão bem sucedida!")
        
        # Verificar colunas existentes
        cursor.execute("SHOW COLUMNS FROM pontos_recolha")
        columns = [column[0] for column in cursor.fetchall()]
        
        if 'created_by' not in columns:
            print("Adicionando coluna created_by...")
            cursor.execute("ALTER TABLE pontos_recolha ADD COLUMN created_by INT")
            
        if 'created_at' not in columns:
            print("Adicionando coluna created_at...")
            cursor.execute("ALTER TABLE pontos_recolha ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP")
            
        # Verificar se tabela users existe
        cursor.execute("SHOW TABLES LIKE 'users'")
        if not cursor.fetchone():
             print("Criando tabela users...")
             cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    email VARCHAR(255) NOT NULL UNIQUE,
                    password VARCHAR(255) NOT NULL,
                    role ENUM('admin', 'client') DEFAULT 'client',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
        conn.commit()
        print("Migração concluída com sucesso!")
        
        conn.close()
    except Exception as e:
        print(f"Erro na migração: {e}")
        print("Certifique-se que o XAMPP (Apache e MySQL) está rodando.")

if __name__ == "__main__":
    migrate_db()
