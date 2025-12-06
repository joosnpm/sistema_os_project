DROP TABLE IF EXISTS item_servico CASCADE;
DROP TABLE IF EXISTS ordem_servico CASCADE;
DROP TABLE IF EXISTS funcionario CASCADE;
DROP TABLE IF EXISTS servico CASCADE;
DROP TABLE IF EXISTS cliente CASCADE;

CREATE TABLE cliente (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    telefone VARCHAR(20),
    email VARCHAR(255) UNIQUE NOT NULL,
    ativo BOOLEAN DEFAULT TRUE NOT NULL
);

CREATE TABLE servico (
    id SERIAL PRIMARY KEY,
    descricao VARCHAR(255) NOT NULL,
    valor_base NUMERIC(10, 2) NOT NULL CHECK (valor_base >= 0),
    ativo BOOLEAN DEFAULT TRUE NOT NULL
);

CREATE TABLE funcionario (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    cargo VARCHAR(100) NOT NULL,
    ativo BOOLEAN DEFAULT TRUE NOT NULL
);

CREATE TABLE ordem_servico (
    id SERIAL PRIMARY KEY,
    cliente_id INTEGER NOT NULL,
    data_abertura TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(50) NOT NULL CHECK (status IN ('aberta', 'em_andamento', 'pausada', 'finalizada', 'cancelada')),
    ativo BOOLEAN DEFAULT TRUE NOT NULL,
    
    CONSTRAINT fk_os_cliente FOREIGN KEY (cliente_id) REFERENCES cliente(id)
);

CREATE TABLE item_servico (
    id SERIAL PRIMARY KEY,
    ordem_servico_id INTEGER NOT NULL,
    servico_id INTEGER NOT NULL,
    valor NUMERIC(10, 2) NOT NULL CHECK (valor >= 0),
    ativo BOOLEAN DEFAULT TRUE NOT NULL,

    CONSTRAINT fk_item_os FOREIGN KEY (ordem_servico_id) REFERENCES ordem_servico(id) ON DELETE CASCADE,
    CONSTRAINT fk_item_servico FOREIGN KEY (servico_id) REFERENCES servico(id)
);

INSERT INTO cliente (nome, telefone, email) VALUES 
('Acme Ltda', '(87) 99999-0000', 'contato@acme.com'),
('Cliente Teste B', '(11) 90000-0000', 'teste@b.com');

INSERT INTO servico (descricao, valor_base) VALUES 
('Formatação de notebook', 150.00),
('Limpeza interna', 80.00),
('Instalação de SSD', 120.00);

INSERT INTO funcionario (nome, cargo) VALUES 
('Maria Silva', 'Técnica de Suporte'),
('João Pedro', 'Analista');

INSERT INTO ordem_servico (cliente_id, data_abertura, status) VALUES 
(1, '2025-11-03 10:00:00', 'aberta');

INSERT INTO item_servico (ordem_servico_id, servico_id, valor) VALUES 
(1, 1, 150.00); 