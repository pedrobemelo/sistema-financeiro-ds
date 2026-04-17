# Sistema Financeiro Simplificado

## Descrição do Sistema

Este projeto consiste em uma aplicação backend desenvolvida com Flask
para controle financeiro pessoal.

O sistema permite o cadastro de usuários, categorias e transações
financeiras (entradas e saídas), possibilitando o controle de saldo
individual por usuário.

Além disso, o sistema implementa validações de regras de negócio e
fornece feedback visual ao usuário através de mensagens (flash
messages).

## Tecnologias Utilizadas

-   Python
-   Flask
-   Flask SQLAlchemy
-   Flask Migrate
-   SQLite
-   HTML + Jinja2
-   Bootstrap

## Estrutura do Banco de Dados

### User

-   id (PK)
-   name (string)
-   email (string)

### Category

-   id (PK)
-   name (string)
-   type (entrada/saida)
-   user_id (FK → User)

### Transaction

-   id (PK)
-   description (string)
-   value (float)
-   type (entrada/saida)
-   date (string)
-   category_id (FK → Category)
-   user_id (FK → User)

## Relacionamentos

-   Um usuário pode ter várias categorias (1:N)
-   Um usuário pode ter várias transações (1:N)
-   Uma categoria pode estar associada a várias transações (1:N)

## Funcionalidades (CRUD)

### Usuários

-   Criar usuário
-   Listar usuários
-   Deletar usuário

### Categorias

-   Criar categoria
-   Listar categorias
-   Deletar categoria

### Transações

-   Criar transação
-   Listar transações
-   Atualizar transação
-   Deletar transação

## Regras de Negócio Implementadas

-   O valor da transação deve ser positivo
-   O tipo da transação deve ser entrada ou saída
-   Toda transação deve estar associada a um usuário e uma categoria
-   O sistema calcula automaticamente o saldo por usuário

## Como Executar

1.  Criar ambiente virtual: python -m venv venv

2.  Ativar: venv\Scripts\activate

3.  Instalar dependências: pip install -r requirements.txt

4.  Rodar migrations: flask db migrate -m "initial" flask db upgrade

5.  Executar: python app.py

## Participantes

-   Nome: Pedro Bernardo Esteves Melo
-   RA: 22505626
