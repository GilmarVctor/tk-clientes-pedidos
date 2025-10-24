# tk-clientes-pedidos

**App Tkinter + SQLite para cadastro de clientes e pedidos.**

Este projeto implementa um sistema de gestão simples de clientes e pedidos utilizando a biblioteca gráfica nativa do Python, **Tkinter**, e o banco de dados embutido **SQLite**.

## Funcionalidades Principais

*   **CRUD Completo de Clientes**: Cadastro, leitura, atualização e exclusão de clientes com validações de campos (Nome, E-mail, Telefone).
*   **Registro de Pedidos**: Criação de pedidos associados a um cliente, com a possibilidade de adicionar múltiplos itens (descrição, quantidade, preço unitário).
*   **Listagem de Pedidos**: Visualização de todos os pedidos registrados, com detalhes dos itens e cálculo automático do valor total.
*   **Banco de Dados SQLite**: O arquivo do banco de dados (`clientes_pedidos.db`) é criado automaticamente na primeira execução.

## Estrutura do Projeto

```
tk-clientes-pedidos/
├── main.py             # Ponto de entrada da aplicação e gerenciador de views.
├── db.py               # Módulo de conexão e inicialização do banco de dados SQLite.
├── models.py           # Definição dos modelos de dados (Cliente, Pedido, ItemPedido) e DAOs (Data Access Objects).
├── utils.py            # Funções de validação de dados (e-mail, telefone, números).
├── README.md           # Este arquivo.
└── views/
    ├── clientes_view.py    # Interface gráfica (View) para o CRUD de Clientes.
    └── pedidos_view.py     # Interface gráfica (View) para o registro e listagem de Pedidos.
```

## Instruções de Uso

1.  **Requisito**: Certifique-se de ter o **Python 3.10 ou superior** instalado. A biblioteca `tkinter` geralmente já vem instalada com o Python.
2.  **Execução**: Navegue até o diretório `tk-clientes-pedidos` e execute o arquivo principal:

    ```bash
    python main.py
    ```

3.  **Primeira Execução**: O arquivo do banco de dados (`clientes_pedidos.db`) será criado automaticamente.

## Teste de Funcionalidades

Para testar o sistema:

1.  Acesse a **Gestão de Clientes** e cadastre pelo menos um cliente, garantindo que as validações funcionam (ex: nome vazio, e-mail inválido).
2.  Acesse a **Gestão de Pedidos** e, na aba **Novo Pedido**:
    *   Selecione o cliente cadastrado.
    *   Adicione múltiplos itens, verificando o cálculo do subtotal e do total do pedido.
    *   Salve o pedido.
3.  Na aba **Listagem de Pedidos**, verifique se o pedido aparece e se a opção **Ver Detalhes** mostra corretamente todos os itens e o total.

