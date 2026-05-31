create database mdcomics; -- Criando o banco de dados.
use mdcomics; -- Usando o banco de dados

-- Tabela estúdio --
create table tb_estudio(
	estu_id int primary key auto_increment,
    estu_nome varchar (50) not null
);
-- Tabela usuário --

create table tb_usuario(
	usu_id int primary key auto_increment,
    usu_nome varchar (200) not null,
    usu_email VARCHAR (250) NOT NULL UNIQUE,
    usu_senha varchar (100)not null,
    usu_data_nascimento date not null,
    usu_estuid INT,
    foreign key(usu_estuid) references tb_estudio(estu_id) -- Chave entrageira vindo de Estúdios.
);


-- Tabela pagamento --
create table tb_pagamento(
	pag_id int primary key auto_increment,
    pag_formapagamento VARCHAR(150)NOT NULL,
    pag_banco VARCHAR(150) NOT NULL
);

-- Tabela Plano --
create table tb_plano(
	plan_id int primary key auto_increment,
    plan_nome varchar(50)not null,
    plan_valor decimal (10,2) not null
);

-- Tabela Assinatura --
create table tb_assinatura(
	assi_id int primary key auto_increment,
    assi_data date not null,
    assi_usuid int,
    assi_planid int,
    assi_formapagamentoid int,
    foreign key (assi_usuid) references tb_usuario(usu_id), -- Chave estrangeira vindo de Usuários
    foreign key (assi_planid) references tb_plano(plan_id), -- Chave estrangeira vindo de Planos
    foreign key (assi_formapagamentoid)references tb_pagamento(pag_id) -- Chave estrangeira vindo de Pagamentos
);



-- Inserindo valores fixos nas tabelas Estúdio e Plano --
insert into tb_estudio(
	estu_nome
)
values
	("Marvel"),
    ("DC"),
    ("Marvel e DC");

insert into tb_plano(
	plan_nome,
    plan_valor
)
values
	("Mensal Básico",29.90),
    ("Mensal Premium",59.90);
    
 -- Finalizando a inserção de valores nas tabelas --
 
 -- SELECTS PARA TESTAR AS TABELAS: ---
select * from tb_usuario;
select * from tb_conteudo;
select * from tb_assinatura;
select * from tb_estudio;
select * from tb_plano;
select * from tb_pagamento;

-- Select com inner join para visualizar melhor os dados completo dos usuários --

SELECT

tb_usuario.usu_id as "ID do Usuário",
tb_usuario.usu_nome as "Nome",
tb_usuario.usu_email as "Email",
tb_usuario.usu_data_nascimento as "Data de Nascimento",

tb_estudio.estu_nome as "Nome do Estúdio",

tb_pagamento.pag_banco as "Nome do banco",
tb_pagamento.pag_formapagamento as "Forma de Pagamento",

tb_plano.plan_nome as "Nome do Plano",
tb_plano.plan_valor as "Valor do Plano",

tb_assinatura.assi_id "ID da Assinatura",
tb_assinatura.assi_data as "Data da Assinatura"

FROM tb_usuario

INNER JOIN tb_estudio
ON tb_usuario.usu_estuid = tb_estudio.estu_id

INNER JOIN tb_assinatura
ON tb_usuario.usu_id = tb_assinatura.assi_usuid

INNER JOIN tb_pagamento
ON tb_assinatura.assi_formapagamentoid = tb_pagamento.pag_id

INNER JOIN tb_plano
ON tb_assinatura.assi_planid = tb_plano.plan_id

ORDER BY tb_usuario.usu_id ASC;