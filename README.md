## API REST • Concessionária 💻

Projeto do curso de BackEnd Python, desenvolvido em equipe para a criação de uma API REST utilizando Django e Django REST Framework.

## Sobre o projeto

A API tem como objetivo gerenciar veículos de uma concessionária, permitindo cadastrar, consultar, atualizar e excluir informações dos automóveis disponíveis.

## Tecnologias utilizadas

![Python](https://img.shields.io/badge/python-%233670A0.svg?style=for-the-badge&logo=python&logoColor=ffdd54)
![Django](https://img.shields.io/badge/django-%23092E20.svg?style=for-the-badge&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)
![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white)  
![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)

## Estrutura inicial

- `config/`: configurações principais do projeto Django.
- `veiculos/`: aplicação responsável pelo gerenciamento dos veículos.
- `manage.py`: ferramenta de gerenciamento do Django.
- `requirements.txt`: dependências do projeto.

## Instalação

Clone o repositório e acesse a pasta:

```bash
git clone URL_DO_REPOSITORIO
cd api-rest-concessionaria
```

Crie e ative o ambiente virtual:

```bash
python -m venv venv
```

No Windows:

```bash
.\venv\Scripts\Activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute as migrações:

```bash
python manage.py migrate
```

Inicie o servidor:

```bash
python manage.py runserver
```

## Como testar a API (Fase de teste - Parte 01)

Nesta primeira etapa de testes, foram criados os testes automatizados básicos e a coleção de requisições para validar os endpoints e os códigos de status (`200`, `201`, `204`, `400`, `404`, `405` e `409`).

### 1. Testes automatizados (Django)

Com o ambiente virtual ativado, execute no terminal:

```bash
python manage.py test
```

### 2. Testes manuais (Postman / Insomnia)

1. Inicie o servidor com `python manage.py runserver`.
2. Importe o arquivo `postman_collection.json` (localizado na raiz do projeto) no Postman ou Insomnia.
3. Execute as requisições da coleção para testar cadastro, listagem, filtros, atualização, venda e validação de erros.

## Desenvolvedores

| Integrante                         | GitHub                                       | LinkedIn                                                  |
| ---------------------------------- | -------------------------------------------- | --------------------------------------------------------- |
| SABRINA MORENO RODRIGUES           | [@usuario](https://github.com/sabrinamoreno) | [Perfil](https://www.linkedin.com/in/sabrinamrodriguess/) |
| MAICK VICTOR OLIVEIRA MOURA        | [@usuario](https://github.com/usuario)       | [Perfil](https://linkedin.com/in/usuario)                 |
| EMERSON JOSÉ MARTINS DO NASCIMENTO | [@usuario](https://github.com/usuario)       | [Perfil](https://linkedin.com/in/usuario)                 |
| ÂNGELO JOAQUIM QUEIROZ DE CASTRO   | [@usuario](https://github.com/usuario)       | [Perfil](https://linkedin.com/in/usuario)                 |
| GILDERLAN BRITO LIMA               | [@usuario](https://github.com/usuario)       | [Perfil](https://linkedin.com/in/usuario)                 |

## Status

![](https://img.shields.io/badge/DESENVOLVIMENTO...-%23DD2C00.svg?style=for-the-badge&logo=&logoColor=white)
<br> <br> <br> <br> <br> <br>

<p align="center">
  <img src="https://img.shields.io/badge/%F0%9F%8C%B4%20From-Maranh%C3%A3o-DA291C?style=for-the-badge&labelColor=003DA5"
       alt="From Maranhão">
  <br><br>
  <img src="https://commons.wikimedia.org/wiki/Special:FilePath/Bandeira_do_Maranh%C3%A3o.svg"
       width="110"
       alt="Bandeira do Maranhão">
</p>

## Como executar o projeto

1. Clone o repositório e entre na pasta:
   ```bash
   git clone https://github.com/sabrinamoreno/api-rest-concessionaria.git
   cd api-rest-concessionaria
   ```
2. Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
   (no Linux/Mac: `source venv/bin/activate`)
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Crie as tabelas do banco de dados (SQLite):
   ```bash
   python manage.py migrate
   ```
5. Inicie o servidor:
   ```bash
   python manage.py runserver
   ```

A API fica disponível em `http://127.0.0.1:8000/`.

## Testando a API com o Postman

O repositório inclui o arquivo `postman_collection.json` com requisições de exemplo.

1. Abra o Postman e clique em **Import**.
2. Selecione o arquivo `postman_collection.json`.
3. Com o servidor rodando (`python manage.py runserver`), execute as requisições da coleção para cadastrar, consultar, atualizar e excluir veículos.



## Endpoints da API

Com o servidor rodando, a API fica disponível em `http://127.0.0.1:8000/`.

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/veiculos/` | Lista todos os veículos |
| POST | `/veiculos/` | Cadastra um novo veículo |
| GET | `/veiculos/{id}/` | Consulta um veículo pelo id |
| PUT | `/veiculos/{id}/` | Atualiza todos os dados de um veículo |
| PATCH | `/veiculos/{id}/` | Atualiza parcialmente um veículo |
| DELETE | `/veiculos/{id}/` | Exclui um veículo |
| GET | `/veiculos/resumo/` | Retorna o resumo dos veículos |

As requisições de exemplo para todas essas rotas estão na coleção `postman_collection.json`.
