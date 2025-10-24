from db import create_connection, DATABASE_FILE
import sqlite3
from datetime import datetime
import os


# --- Modelos de Dados ---

class Cliente:
    def __init__(self, nome, email, telefone, id=None):
        self.id = id
        self.nome = nome
        self.email = email
        self.telefone = telefone

    def __repr__(self):
        return f"Cliente(id={self.id}, nome='{self.nome}')"

    def to_tuple(self):
        return (self.id, self.nome, self.email, self.telefone)


class ItemPedido:
    def __init__(self, descricao, quantidade, preco_unitario, pedido_id=None, id=None):
        self.id = id
        self.pedido_id = pedido_id
        self.descricao = descricao
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario

    @property
    def subtotal(self):
        try:
            return float(self.quantidade) * float(self.preco_unitario)
        except ValueError:
            return 0.0

    def __repr__(self):
        return f"ItemPedido(id={self.id}, descricao='{self.descricao}', subtotal={self.subtotal})"


class Pedido:
    def __init__(self, cliente_id, data_pedido=None, total=0.0, id=None):
        self.id = id
        self.cliente_id = cliente_id
        self.data_pedido = data_pedido if data_pedido else datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.total = total
        self.itens = []  # Lista de objetos ItemPedido

    def calcular_total(self):
        self.total = sum(item.subtotal for item in self.itens)
        return self.total

    def __repr__(self):
        return f"Pedido(id={self.id}, cliente_id={self.cliente_id}, total={self.total})"


# --- Camada de Acesso a Dados (DAO) ---

class ClienteDAO:
    def __init__(self):
        self.db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DATABASE_FILE)

    def _execute(self, query, params=(), fetchone=False, fetchall=False, commit=False):
        conn = create_connection(self.db_path)
        if conn is None:
            return None
        
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            
            if commit:
                conn.commit()
                return cursor.lastrowid
            elif fetchone:
                return cursor.fetchone()
            elif fetchall:
                return cursor.fetchall()
            
        except sqlite3.Error as e:
            print(f"Erro no banco de dados (ClienteDAO): {e}")
            return None
        finally:
            conn.close()

    def create(self, cliente):
        sql = "INSERT INTO CLIENTES (nome, email, telefone) VALUES (?, ?, ?)"
        cliente.id = self._execute(sql, (cliente.nome, cliente.email, cliente.telefone), commit=True)
        return cliente

    def get_all(self):
        sql = "SELECT id, nome, email, telefone FROM CLIENTES ORDER BY nome"
        rows = self._execute(sql, fetchall=True)
        if rows:
            return [Cliente(*row[1:], id=row[0]) for row in rows]
        return []

    def get_by_id(self, cliente_id):
        sql = "SELECT id, nome, email, telefone FROM CLIENTES WHERE id = ?"
        row = self._execute(sql, (cliente_id,), fetchone=True)
        if row:
            return Cliente(*row[1:], id=row[0])
        return None

    def update(self, cliente):
        sql = "UPDATE CLIENTES SET nome = ?, email = ?, telefone = ? WHERE id = ?"
        self._execute(sql, (cliente.nome, cliente.email, cliente.telefone, cliente.id), commit=True)
        return cliente

    def delete(self, cliente_id):
        sql = "DELETE FROM CLIENTES WHERE id = ?"
        self._execute(sql, (cliente_id,), commit=True)
        return True


class PedidoDAO:
    def __init__(self):
        self.db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DATABASE_FILE)

    def _execute(self, query, params=(), fetchone=False, fetchall=False, commit=False):
        conn = create_connection(self.db_path)
        if conn is None:
            return None
        
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            
            if commit:
                conn.commit()
                return cursor.lastrowid
            elif fetchone:
                return cursor.fetchone()
            elif fetchall:
                return cursor.fetchall()
            
        except sqlite3.Error as e:
            print(f"Erro no banco de dados (PedidoDAO): {e}")
            return None
        finally:
            conn.close()

    def create(self, pedido):
        # 1. Salva o pedido
        sql_pedido = "INSERT INTO PEDIDOS (cliente_id, data_pedido, total) VALUES (?, ?, ?)"
        pedido.id = self._execute(sql_pedido, (pedido.cliente_id, pedido.data_pedido, pedido.total), commit=True)
        
        # 2. Salva os itens do pedido
        if pedido.id:
            for item in pedido.itens:
                item.pedido_id = pedido.id
                self._create_item(item)
        
        return pedido

    def _create_item(self, item):
        sql_item = "INSERT INTO ITENS_PEDIDO (pedido_id, descricao, quantidade, preco_unitario) VALUES (?, ?, ?, ?)"
        item.id = self._execute(sql_item, (item.pedido_id, item.descricao, item.quantidade, item.preco_unitario), commit=True)
        return item

    def get_all(self):
        sql = """
            SELECT 
                p.id, p.cliente_id, p.data_pedido, p.total, c.nome
            FROM 
                PEDIDOS p
            JOIN 
                CLIENTES c ON p.cliente_id = c.id
            ORDER BY 
                p.data_pedido DESC
        """
        rows = self._execute(sql, fetchall=True)
        pedidos_com_nome = []
        if rows:
            for row in rows:
                # row[0]=p.id, row[1]=p.cliente_id, row[2]=p.data_pedido, row[3]=p.total, row[4]=c.nome
                pedido = Pedido(id=row[0], cliente_id=row[1], data_pedido=row[2], total=row[3])
                # Retorna o objeto Pedido e o nome do cliente
                pedidos_com_nome.append((pedido, row[4])) 
        return pedidos_com_nome

    def get_by_id(self, pedido_id):
        sql = "SELECT id, cliente_id, data_pedido, total FROM PEDIDOS WHERE id = ?"
        row = self._execute(sql, (pedido_id,), fetchone=True)
        if row:
            pedido = Pedido(*row[1:], id=row[0])
            pedido.itens = self.get_items_by_pedido_id(pedido_id)
            return pedido
        return None

    def get_items_by_pedido_id(self, pedido_id):
        sql = "SELECT id, pedido_id, descricao, quantidade, preco_unitario FROM ITENS_PEDIDO WHERE pedido_id = ?"
        rows = self._execute(sql, (pedido_id,), fetchall=True)
        if rows:
            # ItemPedido(descricao, quantidade, preco_unitario, pedido_id=None, id=None)
            return [ItemPedido(row[2], row[3], row[4], pedido_id=row[1], id=row[0]) for row in rows]
        return []

    def delete(self, pedido_id):
        # A exclusão em cascata deve cuidar dos ITENS_PEDIDO (definido em db.py)
        sql = "DELETE FROM PEDIDOS WHERE id = ?"
        self._execute(sql, (pedido_id,), commit=True)
        return True

