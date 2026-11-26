import streamlit as st
import banco

st.set_page_config(page_title="Lojas Express - Clique e Retire", page_icon="🛍️")
st.title("🛍️ Lojas Express — Clique e Retire")

aba_cliente, aba_loja, aba_retiradas = st.tabs([
    "🛒 Fazer Pedido (Cliente)", 
    "📦 Cadastrar Produto (Loja)", 
    "🏪 Painel de Retiradas"
])

# --- ABA 1: CLIENTE PEDE PELO SITE ---
with aba_cliente:
    st.subheader("Escolha seus itens para retirar na loja")
    df_produtos = banco.listar_produtos()

    if df_produtos.empty:
        st.info("Nenhum produto cadastrado na loja ainda. Cadastre na aba ao lado!")
    else:
        st.dataframe(df_produtos[["nome", "categoria", "preco"]], use_container_width=True)
        
        with st.form("form_pedido", clear_on_submit=True):
            cliente = st.text_input("Seu Nome Completo")
            produto_escolhido = st.selectbox("Produto", df_produtos["nome"].tolist())
            qtd = st.number_input("Quantidade", min_value=1, step=1)
            pedir = st.form_submit_button("Finalizar Pedido para Retirada")

            if pedir:
                if cliente.strip() == "":
                    st.warning("Informe seu nome para identificar o pedido na loja.")
                else:
                    preco_unit = float(df_produtos.loc[df_produtos["nome"] == produto_escolhido, "preco"].values[0])
                    total = preco_unit * qtd
                    banco.fazer_pedido(cliente, produto_escolhido, qtd, total)
                    st.success(f"Pedido confirmado! Total: R$ {total:.2f}. Pode retirar no balcão!")

# --- ABA 2: LOJA CADASTRA PRODUTOS ---
with aba_loja:
    st.subheader("Novo Produto no Catálogo")
    with st.form("form_produto", clear_on_submit=True):
        nome_prod = st.text_input("Nome do produto (ex: Barra de Chocolate, Sandália, Salgadinho)")
        categoria_prod = st.selectbox("Categoria", ["Doces e Chocolates", "Salgadinhos e Snacks", "Roupas", "Calçados e Sandálias", "Utilidades"])
        preco_prod = st.number_input("Preço (R$)", min_value=0.10, step=0.50)
        salvar = st.form_submit_button("Cadastrar Produto")

        if salvar:
            if nome_prod.strip() == "":
                st.warning("O nome do produto é obrigatório.")
            else:
                banco.cadastrar_produto(nome_prod, categoria_prod, preco_prod)
                st.success(f"Produto '{nome_prod}' adicionado à loja!")

# --- ABA 3: BALCÃO DE RETIRADA ---
with aba_retiradas:
    st.subheader("Pedidos Aguardando Retirada na Loja")
    df_pedidos = banco.listar_pedidos()
    st.dataframe(df_pedidos, use_container_width=True)
