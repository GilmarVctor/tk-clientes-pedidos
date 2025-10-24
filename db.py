import sqlite3
from sqlite3 import Error
import os

# Define o nome do arquivo do banco de dados
DATABASE_FILE = "clientes_pedidos.db"

def create_connection(db_file):
    """Cria uma conexão com o banco de dados SQLite especificado por db_file."""
    conn = None
    try:
        # O connect() cria o arquivo se ele não existir
        conn = sqlite3.connect(db_file)
        return conn
    except Error as e:
        print(f"Erro ao conectar ao banco de dados: {e}")
    return conn

def create_tables(conn):
    """Cria as tabelas CLIENTES, PEDIDOS e ITENS_PEDIDO se elas não existirem."""
    
    # Tabela CLIENTES
    sql_create_clientes_table = """ CREATE TABLE IF NOT EXISTS CLIENTES (
                                        id integer PRIMARY KEY,
                                        nome text NOT NULL,
                                        email text,
                                        telefone text
                                    ); """

    # Tabela PEDIDOS
    # data_pedido será armazenado como texto (ISO8601 strings)
    sql_create_pedidos_table = """CREATE TABLE IF NOT EXISTS PEDIDOS (
                                    id integer PRIMARY KEY,
                                    cliente_id integer NOT NULL,
                                    data_pedido text NOT NULL,
                                    total real NOT NULL DEFAULT 0.0,
                                    FOREIGN KEY (cliente_id) REFERENCES CLIENTES (id) ON DELETE CASCADE
                                );"""

    # Tabela ITENS_PEDIDO
    sql_create_itens_pedido_table = """CREATE TABLE IF NOT EXISTS ITENS_PEDIDO (
                                        id integer PRIMARY KEY,
                                        pedido_id integer NOT NULL,
                                        descricao text NOT NULL,
                                        quantidade integer NOT NULL,
                                        preco_unitario real NOT NULL,
                                        FOREIGN KEY (pedido_id) REFERENCES PEDIDOS (id) ON DELETE CASCADE
                                    );"""

    try:
        c = conn.cursor()
        c.execute(sql_create_clientes_table)
        c.execute(sql_create_pedidos_table)
        c.execute(sql_create_itens_pedido_table)
        conn.commit()
    except Error as e:
        print(f"Erro ao criar tabelas: {e}")

def initialize_database():
    """Inicializa o banco de dados, criando a conexão e as tabelas."""
    # O banco de dados será criado no diretório raiz do projeto
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DATABASE_FILE)
    conn = create_connection(db_path)
    if conn is not None:
        create_tables(conn)
        conn.close()
        # print(f"Banco de dados '{DATABASE_FILE}' inicializado com sucesso.")
    else:
        print("Erro! Não foi possível criar a conexão com o banco de dados.")
    return db_path

if __name__ == '__main__':
    initialize_database()

