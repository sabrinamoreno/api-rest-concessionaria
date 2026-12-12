## API REST • Concessionária 💻

Projeto do curso de BackEnd Python, desenvolvido em equipe para a criação e evolução de uma API REST utilizando **Django**, **Django REST Framework (DRF)**, **MySQL 8.0** e **Docker**.

## Sobre o projeto

A API gerencia as operações de uma concessionária de veículos, permitindo cadastrar e consultar **marcas**, **clientes**, **veículos** e **vendas**, com controle de integridade referencial no banco de dados e regras de negócio para venda e exclusão de registros em uso.

## Tecnologias utilizadas

![Python](https://img.shields.io/badge/python-%233670A0.svg?style=for-the-badge&logo=python&logoColor=ffdd54)
![Django](https://img.shields.io/badge/django-%23092E20.svg?style=for-the-badge&logo=django&logoColor=white)
![DjangoREST](https://img.shields.io/badge/DJANGO-REST-ff1709?style=for-the-badge&logo=django&logoColor=white&color=ff1709&labelColor=gray)
![MySQL](https://img.shields.io/badge/mysql-4479A1.svg?style=for-the-badge&logo=mysql&logoColor=white)
![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)
![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)

## Estrutura do projeto

- `config/`: configurações principais do projeto Django (`settings.py`, `urls.py`).
- `veiculos/`: aplicação principal contendo `models.py`, `serializers.py`, `views.py`, `urls.py`, `admin.py`, `tests.py` e `migrations/`.
- `docs/`: prints do DBeaver e coleção de requisições do Postman atualizada.
- `docker-compose.yml`: definição do container MySQL 8.0 com volume persistente e *healthcheck*.
- `.env.example`: modelo das variáveis de ambiente utilizadas pelo Docker e pelo Django.
- `manage.py`: ferramenta de linha de comando do Django.
- `requirements.txt`: dependências do projeto (`Django`, `djangorestframework`, `mysqlclient`, `python-dotenv`).

---

## Modelagem do Banco de Dados (Diagrama ER)

```mermaid
erDiagram
    MARCA ||--o{ VEICULO : "possui (1:N)"
    VEICULO ||--o| VENDA : "gera (1:1)"
    CLIENTE ||--o{ VENDA : "realiza (1:N)"

    MARCA {
        int id PK
        string nome UK
        string pais_origem
        int ano_fundacao
        boolean ativa
    }

    CLIENTE {
        int id PK
        string nome
        string cpf UK
        string telefone
        string cidade
    }

    VEICULO {
        int id PK
        int marca_id FK
        string modelo
        int ano
        int quilometragem
        decimal preco
        string combustivel
        boolean vendido
        datetime data_cadastro
    }

    VENDA {
        int id PK
        int veiculo_id FK_UK
        int cliente_id FK
        datetime data_venda
        decimal valor_final
        decimal desconto
        string forma_pagamento
    }