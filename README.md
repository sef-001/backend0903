# atvdd090326

📚 StudyManager API

API RESTful desenvolvida para gerenciamento de usuários, cursos e matrículas, aplicando conceitos de Arquitetura Limpa, Clean Code, ORM e boas práticas de desenvolvimento de APIs.

🎯 Objetivo

O projeto tem como objetivo criar uma API capaz de:

Cadastrar usuários

Cadastrar cursos

Matricular usuários em cursos

Consultar informações relacionadas

Atualizar e excluir registros

Além disso, a aplicação foi estruturada seguindo princípios de Clean Architecture, separando responsabilidades em diferentes camadas.

⚙️ Tecnologias utilizadas

Python

FastAPI

SQLAlchemy (ORM)

SQLite

Pydantic

Uvicorn

🏗️ Arquitetura do Projeto

O projeto foi organizado seguindo princípios de Arquitetura Limpa, separando as responsabilidades em camadas bem definidas.

studymanager/
│
├── app/
│ ├── controllers
│ ├── services
│ ├── repositories
│ ├── entities
│ ├── schemas
│ ├── core
│ └── utils
│
├── requirements.txt
└── README.md
Camadas

Controllers

Recebem as requisições HTTP

Chamam os serviços

Retornam as respostas da API

Services

Contêm as regras de negócio

Validam dados

Controlam o fluxo da aplicação

Repositories

Responsáveis pelo acesso ao banco de dados

Entities / Models

Representam as tabelas do banco

Infrastructure

Configuração do banco e dependências

Essa organização reduz acoplamento e facilita manutenção e escalabilidade.

🗄️ Modelagem do Banco
User
Campo Tipo
id integer
name string
email string (único)
created_at datetime
Course
Campo Tipo
id integer
title string
description string
workload integer
Enrollment
Campo Tipo
id integer
user_id integer
course_id integer
enrolled_at datetime
🔗 Relacionamentos

Um User pode possuir várias Enrollments

Um Course pode possuir várias Enrollments

Uma Enrollment pertence a User e Course

🚀 Como executar o projeto
1️⃣ Clonar o projeto
git clone <repositorio>
2️⃣ Entrar na pasta
cd studymanager
3️⃣ Instalar dependências
pip install -r requirements.txt
4️⃣ Executar a API
uvicorn app.main:app --reload
5️⃣ Acessar documentação

FastAPI gera documentação automática.

http://127.0.0.1:8000/docs
📡 Endpoints da API
👤 Usuários
Método Endpoint Descrição
POST /users Criar usuário
GET /users Listar usuários
GET /users/{id} Buscar usuário
PUT /users/{id} Atualizar usuário
DELETE /users/{id} Remover usuário
📘 Cursos
Método Endpoint Descrição
POST /courses Criar curso
GET /courses Listar cursos
GET /courses/{id} Buscar curso
PUT /courses/{id} Atualizar curso
DELETE /courses/{id} Remover curso
📝 Matrículas
Método Endpoint Descrição
POST /enrollments Criar matrícula
🔍 Consulta Relacional
Método Endpoint Descrição
GET /users/{id}/courses Lista cursos do usuário
📦 Exemplo de resposta da API
Sucesso
{
"success": true,
"message": "User created successfully",
"data": {
"id": 1,
"name": "CJ",
"email": "carljohson@email.com"
}
}
Erro
{
"success": false,
"message": "User not found",
"data": null
}
🧠 Boas práticas aplicadas

O projeto segue princípios de Clean Code:

nomes claros e significativos

métodos pequenos

separação de responsabilidades

regras de negócio fora do controller

tratamento centralizado de erros respostas padronizadas

Projeto desenvolvido para fins acadêmicos na disciplina de Arquitetura de Software / APIs REST.

