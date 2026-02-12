import json
import os
import mysql.connector
from mysql.connector import Error

# ======================
# CONFIGURAÇÕES
# ======================
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = ""  # Coloque a senha do root aqui, se tiver
DB_NAME = "geo_db"

# Caminho absoluto do JSON (robusto)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(BASE_DIR, "..", "data", "a.json")


def main():
    conn = None
    cursor = None

    try:
        # Conecta ao MySQL
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD
        )
        cursor = conn.cursor()

        # Cria o banco de dados se não existir
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        cursor.execute(f"USE {DB_NAME}")

        # Cria a tabela 'locais' se não existir
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS locais (
            id INT AUTO_INCREMENT PRIMARY KEY,
            codigo_apa VARCHAR(50),
            descricao VARCHAR(255),
            data_inici DATE,
            latitude DOUBLE,
            longitude DOUBLE,
            morada VARCHAR(255),
            codigo_pos VARCHAR(20),
            localidade VARCHAR(100)
        )
        """)

        # Lê o arquivo JSON
        if not os.path.exists(JSON_PATH):
            raise FileNotFoundError(f"Arquivo JSON não encontrado: {JSON_PATH}")

        with open(JSON_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Insere os dados na tabela
        for feature in data.get("features", []):
            props = feature.get("properties", {})

            cursor.execute("""
            INSERT INTO locais (
                codigo_apa, descricao, data_inici,
                latitude, longitude, morada,
                codigo_pos, localidade
            ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """, (
                props.get("codigo_apa"),
                props.get("descricao"),
                props.get("data_inici", "")[:10] if props.get("data_inici") else None,
                props.get("latitude"),
                props.get("longitude"),
                props.get("morada"),
                props.get("codigo_pos"),
                props.get("localidade")
            ))

        conn.commit()
        print("✔ Base criada e dados importados com sucesso")

    except FileNotFoundError as fe:
        print("❌ Erro:", fe)
    except Error as e:
        print("❌ Erro no MySQL:", e)
    except Exception as ex:
        print("❌ Erro inesperado:", ex)
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()


if __name__ == "__main__":
    main()