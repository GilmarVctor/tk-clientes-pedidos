import tkinter as tk
from tkinter import ttk
import sys
import os

# Adiciona o diretório raiz do projeto ao path para resolver a importação do db
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Importa as views
from views.clientes_view import ClientesView
from views.pedidos_view import PedidosView

# Importa a função de inicialização do banco
from db import initialize_database


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tkinter Clientes e Pedidos")
        self.geometry("800x600")
        
        # Inicializa o banco de dados (cria o arquivo e as tabelas se não existirem)
        initialize_database()

        # Container para as Views
        container = ttk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        
        # Cria as Views e as armazena no dicionário
        for F in (MenuPrincipal, ClientesView, PedidosView):
            page_name = F.__name__
            frame = F(master=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("MenuPrincipal")

    def show_frame(self, page_name):
        """Mostra a frame para o nome de página dado."""
        frame = self.frames[page_name]
        
        # Recarrega dados antes de mostrar a frame (para garantir dados atualizados)
        if page_name == "PedidosView":
            frame.load_clientes_for_combo()
            frame.load_pedidos()
        elif page_name == "ClientesView":
            frame.load_clientes()
            
        frame.tkraise()


class MenuPrincipal(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        main_frame = ttk.Frame(self, padding="20")
        main_frame.place(relx=0.5, rely=0.5, anchor="center")

        ttk.Label(main_frame, text="Sistema de Clientes e Pedidos", font=("Arial", 18, "bold")).pack(pady=20)
        
        ttk.Button(main_frame, text="Gestão de Clientes", 
                   command=lambda: controller.show_frame("ClientesView"), 
                   width=30).pack(pady=10)
                   
        ttk.Button(main_frame, text="Gestão de Pedidos", 
                   command=lambda: controller.show_frame("PedidosView"), 
                   width=30).pack(pady=10)
                   
        ttk.Button(main_frame, text="Sair", 
                   command=controller.quit, 
                   width=30).pack(pady=10)

if __name__ == "__main__":
    app = App()
    app.mainloop()

