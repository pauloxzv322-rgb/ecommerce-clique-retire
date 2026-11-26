CREATE DATABASE loja_retirada;
USE loja_retirada;

-- 1. Tabela de produtos (chocolates, salgadinhos, roupas, sandálias, etc.)
CREATE TABLE produtos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(60) NOT NULL,
    categoria VARCHAR(30) NOT NULL,
    preco DECIMAL(7,2) NOT NULL
);

-- 2. Tabela de pedidos para retirada na loja
CREATE TABLE pedidos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cliente_nome VARCHAR(60) NOT NULL,
    produto_nome VARCHAR(60) NOT NULL,
    quantidade INT NOT NULL,
    valor_total DECIMAL(8,2) NOT NULL,
    status_retirada VARCHAR(30) DEFAULT 'Aguardando Retirada'
);

-- 3. Criar usuário exclusivo para essa aplicação
CREATE USER 'app_loja'@'localhost' IDENTIFIED BY 'App@Loja2026';
GRANT SELECT, INSERT, UPDATE ON loja_retirada.* TO 'app_loja'@'localhost';
FLUSH PRIVILEGES;
