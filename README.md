# 🛍️ Lojas Express — Sistema Clique e Retire

Aplicação web desenvolvida em **Python** com **Streamlit** e banco de dados **MySQL** que simula um sistema de e-commerce na modalidade *Clique e Retire* (onde o cliente realiza o pedido online e retira diretamente no balcão da loja física).

## 🚀 Funcionalidades

* **🛒 Área do Cliente:** Visualização do catálogo de produtos disponíveis, seleção de itens, escolha da quantidade, cálculo automático do valor total e registro do pedido para retirada.
* **📦 Área da Loja (Catálogo):** Cadastro de novos produtos organizados por categorias (*Doces e Chocolates*, *Salgadinhos e Snacks*, *Roupas*, *Calçados e Sandálias* e *Utilidades*).
* **🏪 Painel de Retiradas:** Acompanhamento em tempo real dos pedidos realizados pelos clientes e seus respectivos status de entrega no balcão.

## 🛠️ Tecnologias Utilizadas

* **Python 3.12**
* **Streamlit** (Interface web interativa)
* **MySQL** (Banco de dados relacional)
* **MySQL Connector Python** (Conexão entre Python e MySQL)
* **Pandas** (Manipulação e exibição tabular dos dados)

## 📁 Estrutura do Projeto

```text
ECOMMERCE_LOJA/
├── app.py          # Interface principal da aplicação em Streamlit
├── banco.py        # Módulo de conexão e operações SQL (INSERT e SELECT)
├── banco.sql       # Script de criação do banco de dados, tabelas e usuário
├── .gitignore      # Arquivos ignorados pelo Git
└── README.md       # Documentação do projeto
```

## ⚙️ Como Rodar o Projeto Localmente

### 1. Pré-requisitos
Certifique-se de ter instalados na sua máquina:
* [Python 3.10+](https://python.org)
* [MySQL Server & Workbench](https://mysql.com)

### 2. Configurar o Banco de Dados
1. Abra o **MySQL Workbench** conectado ao seu servidor local (`root`).
2. Abra o arquivo `banco.sql` deste repositório e execute todo o script para criar o banco `loja_retirada`, as tabelas `produtos` e `pedidos`, e o usuário da aplicação (`app_loja`).

### 3. Clonar o Repositório e Instalar as Dependências
No terminal, execute:

```bash
git clone https://github.com
cd ecommerce-clique-retire
pip install streamlit mysql-connector-python pandas
```

### 4. Executar a Aplicação
Inicie o servidor do Streamlit:

```bash
python -m streamlit run app.py
```

O sistema abrirá automaticamente no seu navegador em `http://localhost:8501`.

---

Desenvolvido por **Paulo Silva** ([pauloxzv322-rgb](https://github.com)).
