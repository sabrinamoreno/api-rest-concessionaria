# 🚗 API REST • Concessionária

Projeto desenvolvido em equipe durante o curso de BackEnd Python, com o objetivo de construir uma API REST para gerenciamento de veículos de uma concessionária, utilizando Django e Django REST Framework.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54" alt="Python">
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/DRF-CC0000?style=for-the-badge&logo=django&logoColor=white" alt="Django REST Framework">
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/Git-F05033?style=for-the-badge&logo=git&logoColor=white" alt="Git">
  <img src="https://img.shields.io/badge/GitHub-121011?style=for-the-badge&logo=github&logoColor=white" alt="GitHub">
</p>

## 📌 Sobre o projeto

A API REST de Concessionária permite gerenciar o estoque de veículos, oferecendo funcionalidades para cadastrar, consultar, atualizar e excluir automóveis.

Além das operações CRUD, o sistema possui filtros por marca, combustível e preço máximo, funcionalidade para registrar vendas e uma rota de resumo com informações sobre os veículos cadastrados.

O projeto foi desenvolvido com foco na aplicação prática dos conceitos de desenvolvimento BackEnd, criação de APIs REST, validações, organização de código e testes automatizados.

## 🛠️ Tecnologias utilizadas

- **Python 3** – Linguagem de programação.
- **Django** – Framework para desenvolvimento Web.
- **Django REST Framework** – Construção da API REST.
- **SQLite** – Banco de dados.
- **Git e GitHub** – Controle de versão e colaboração em equipe.
- **Postman / Insomnia** – Testes das requisições HTTP.

## 📂 Estrutura do projeto

```text
api-rest-concessionaria/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── veiculos/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── venv/
├── .gitignore
├── db.sqlite3
├── manage.py
├── requirements.txt
├── postman_collection.json
└── README.md
```

## 🚀 Instalação e execução

### 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

Acesse a pasta do projeto:

```bash
cd api-rest-concessionaria
```

### 2. Crie o ambiente virtual

```bash
python -m venv venv
```

### 3. Ative o ambiente virtual

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Execute as migrações

```bash
python manage.py migrate
```

### 6. Inicie o servidor

```bash
python manage.py runserver
```

A API estará disponível em:

```text
http://127.0.0.1:8000/
```

**Endpoint principal:**

```text
http://127.0.0.1:8000/api/veiculos/
```

## 🚘 Funcionalidades

### 1. Gerenciamento de veículos (CRUD)

A API permite realizar as operações básicas de gerenciamento:

- Cadastrar novos veículos.
- Listar todos os veículos.
- Consultar um veículo pelo ID.
- Atualizar informações completas ou parciais.
- Excluir veículos cadastrados.

### 2. Filtros

É possível filtrar os veículos utilizando parâmetros na URL:

| Parâmetro   | Descrição               | Exemplo               |
| ----------- | ----------------------- | --------------------- |
| marca       | Filtra pela marca       | ?marca=Honda          |
| combustivel | Filtra pelo combustível | ?combustivel=gasolina |
| preco_max   | Define o preço máximo   | ?preco_max=100000     |

Os filtros também podem ser combinados.

Exemplo:

```text
/api/veiculos/?marca=Honda&combustivel=gasolina
```

### 3. Registro de venda

A API possui uma ação específica para registrar a venda de um veículo:

```http
POST /api/veiculos/{id}/vender/
```

Ao realizar a venda, o campo vendido é atualizado para true.

Caso o veículo já tenha sido vendido, a API retorna o status HTTP 409 Conflict, impedindo uma nova venda.

### 4. Resumo da concessionária

A rota de resumo apresenta informações sobre o estoque:

```http
GET /api/veiculos/resumo/
```

Retorna:

- Total de veículos cadastrados.
- Quantidade de veículos vendidos.
- Quantidade de veículos disponíveis.

## 🔗 Endpoints da API

| Método HTTP | Endpoint                   | Descrição                          |
| ----------- | -------------------------- | ---------------------------------- |
| GET         | /api/veiculos/             | Lista todos os veículos            |
| POST        | /api/veiculos/             | Cadastra um veículo                |
| GET         | /api/veiculos/{id}/        | Consulta um veículo                |
| PUT         | /api/veiculos/{id}/        | Atualiza todos os campos editáveis |
| PATCH       | /api/veiculos/{id}/        | Atualiza campos específicos        |
| DELETE      | /api/veiculos/{id}/        | Exclui um veículo                  |
| POST        | /api/veiculos/{id}/vender/ | Registra a venda                   |
| GET         | /api/veiculos/resumo/      | Apresenta o resumo do estoque      |

## 📦 Modelo de dados

O modelo Veiculo possui os seguintes campos:

| Campo         | Tipo          | Descrição                       |
| ------------- | ------------- | ------------------------------- |
| id            | AutoField     | Identificador do veículo        |
| marca         | CharField     | Marca do veículo                |
| modelo        | CharField     | Modelo do veículo               |
| ano           | IntegerField  | Ano de fabricação               |
| quilometragem | IntegerField  | Quilometragem do veículo        |
| preco         | DecimalField  | Preço do veículo                |
| combustivel   | CharField     | Tipo de combustível             |
| vendido       | BooleanField  | Indica se o veículo foi vendido |
| data_cadastro | DateTimeField | Data de cadastro                |

**Tipos de combustível disponíveis:**

- Flex
- Gasolina
- Diesel
- Elétrico

## 🧪 Exemplos de requisições

### 1. Cadastrar veículo (POST)

**Endpoint:**

```http
POST /api/veiculos/
```

**Corpo da requisição (JSON):**

```json
{
  "marca": "Honda",
  "modelo": "Civic",
  "ano": 2024,
  "quilometragem": 15000,
  "preco": "125000.00",
  "combustivel": "gasolina",
  "vendido": false
}
```

**Resposta esperada:** 201 Created

### 2. Listar veículos (GET)

```http
GET /api/veiculos/
```

**Resposta esperada:** 200 OK

Retorna a lista de veículos cadastrados.

### 3. Consultar veículo (GET)

```http
GET /api/veiculos/1/
```

**Resposta esperada:** 200 OK

Retorna os dados do veículo correspondente ao ID informado.

### 4. Atualizar veículo (PUT)

```http
PUT /api/veiculos/1/
```

**Corpo da requisição (JSON):**

```json
{
  "marca": "Toyota",
  "modelo": "Corolla",
  "ano": 2023,
  "quilometragem": 25000,
  "preco": "115000.00",
  "combustivel": "flex",
  "vendido": false
}
```

**Resposta esperada:** 200 OK

### 5. Atualizar parcialmente (PATCH)

```http
PATCH /api/veiculos/1/
```

**Corpo da requisição (JSON):**

```json
{
  "preco": "110000.00"
}
```

**Resposta esperada:** 200 OK

### 6. Excluir veículo (DELETE)

```http
DELETE /api/veiculos/1/
```

**Resposta esperada:** 204 No Content

### 7. Registrar venda (POST)

```http
POST /api/veiculos/1/vender/
```

**Resposta esperada:** 200 OK

```json
{
  "mensagem": "Veículo vendido com sucesso!"
}
```

Caso o veículo já esteja vendido:

**Resposta:** 409 Conflict

```json
{
  "erro": "Este veículo já foi vendido."
}
```

### 8. Consultar resumo (GET)

```http
GET /api/veiculos/resumo/
```

**Exemplo de resposta:**

```json
{
  "total_veiculos": 2,
  "veiculos_vendidos": 2,
  "veiculos_disponiveis": 0
}
```

## ✅ Validações e tratamento de erros

A API possui validações para garantir a integridade dos dados:

- O ano do veículo deve estar entre 1990 e o ano atual mais um.
- A quilometragem não pode ser negativa.
- O tipo de combustível deve corresponder às opções disponíveis.
- Um veículo já vendido não pode ser vendido novamente.

**Principais códigos HTTP utilizados:**

| Código | Significado                      |
| ------ | -------------------------------- |
| 200    | Requisição realizada com sucesso |
| 201    | Recurso criado                   |
| 204    | Recurso excluído com sucesso     |
| 400    | Dados inválidos                  |
| 404    | Recurso não encontrado           |
| 405    | Método HTTP não permitido        |
| 409    | Conflito: veículo já vendido     |

## 🧪 Testes

O projeto possui testes automatizados utilizando o TestCase do Django e o APIClient do Django REST Framework.

Para executar os testes, utilize:

```bash
python manage.py test veiculos
```

Os testes verificam:

- Operações de CRUD (listagem, consulta, cadastro, atualização e exclusão) para marcas, clientes, veículos e vendas.
- Validação de ano inválido, quilometragem negativa e combustível inválido.
- Validação de campos únicos (nome da marca e CPF do cliente) e chaves estrangeiras inexistentes.
- Consulta de registros inexistentes (404) e métodos HTTP não permitidos (405).
- Filtros por atributos e relacionamentos (`marca_id`, `marca`, `combustivel`, `preco_max`, `cliente` e `veiculo`) e rota de resumo do estoque.
- Registro de venda e prevenção de venda duplicada (400 e 409).
- Proteção contra exclusão (409) de marcas, clientes e veículos com registros vinculados.

**Resultado dos testes executados durante o desenvolvimento:**

```text
Ran 29 tests

OK
```

Também é possível realizar testes manuais utilizando Postman ou Insomnia.

### Coleção de requisições

O arquivo postman_collection.json, disponível na raiz do projeto, contém requisições para auxiliar na validação dos endpoints.

1. Inicie o servidor.
2. Importe a coleção no Postman.
3. Execute as requisições para testar as funcionalidades da API.

## 🗄️ Documentação do Banco de Dados

O banco de dados foi desenvolvido utilizando MySQL, com gerenciamento das tabelas e visualização dos relacionamentos por meio do DBeaver.

### Diagrama Entidade-Relacionamento (DER)

O diagrama apresenta as entidades do sistema e seus respectivos relacionamentos.

![Diagrama ER](docs/diagrama_er.png)

### Estrutura das Tabelas

**Tabela: Marca**

![Tabela Marca](docs/veiculos_marca.png)

**Tabela: Cliente**

![Tabela Cliente](docs/veiculos_cliente.png)

**Tabela: Veículo**

![Tabela Veículo](docs/veiculos_veiculos.png)

**Tabela: Venda**

![Tabela Venda](docs/veiculos_venda.png)

## 👥 Desenvolvedores

| Integrante                         | GitHub                                          | Responsabilidade                                                                                                          |
| ---------------------------------- | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Sabrina Moreno Rodrigues           | [@usuario](https://github.com/sabrinamoreno)    | Estrutura inicial Django, Configuração do ambiente Docker e MySQL, Modelagem de dados Serializers, Validações, Migrations |
| Emerson José Martins do Nascimento | [@usuario](https://github.com/emerson-nasc)     | Testes da API                                                                                                             |
| Ângelo Joaquim Queiroz de Castro   | [@usuario](https://github.com/angeloJQC)        | Organização e Testes                                                                                                      |
| Gilderlan Brito Lima               | [@usuario](https://github.com/gilderlanbl-blip) | Documentação do Projeto                                                                                                   |

## 📌 Status do projeto

![Status](https://img.shields.io/badge/STATUS-EM_DESENVOLVIMENTO...-DD2C00?style=for-the-badge)

<p align="center">
  <img src="https://img.shields.io/badge/%F0%9F%8C%B4%20From-Maranh%C3%A3o-DA291C?style=for-the-badge&labelColor=003DA5" />
</p>

<p align="center">
  <img src="https://commons.wikimedia.org/wiki/Special:FilePath/Bandeira_do_Maranh%C3%A3o.svg" width="120" alt="Bandeira do Maranhão" />
</p>

<p align="center">
  Desenvolvido com 💜 e tecnologia no Maranhão.
</p>
