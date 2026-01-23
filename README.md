Gerenciador de Projetos – Django

Este projeto foi desenvolvido como trabalho prático da disciplina, utilizando o framework Django para o desenvolvimento de uma aplicação backend em Python.

O sistema tem como objetivo permitir o gerenciamento de projetos e atividades, seguindo o padrão Model-View-Template (MVT), além de disponibilizar uma API RESTful protegida por autenticação via token.

---

Tecnologias Utilizadas

- Python 3.11
- Django
- Django REST Framework
- SQLite
- Bootstrap

---

Descrição Geral

A aplicação permite:
- Criar e gerenciar projetos
- Definir atividades associadas a cada projeto
- Acompanhar o status dos projetos e das atividades
- Gerenciar os dados por meio do painel administrativo do Django
- Consumir dados via API REST autenticada por token

---

Configuração do Ambiente

1. Criar e ativar o ambiente virtual:

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Instalar as dependências:

```bash
pip install -r requirements.txt
```

3. Aplicar as migrations:

```bash
python manage.py migrate
```

4. Criar um superusuário para acesso ao admin:

```bash
python manage.py createsuperuser
```

5. Executar o servidor:

```bash
python manage.py runserver
```

---

Acesso ao Sistema

- Interface web: http://127.0.0.1:8000/
- Painel administrativo: http://127.0.0.1:8000/admin/

---

API REST

Endpoint principal:

GET / POST  
http://127.0.0.1:8000/api/projetos/

Autenticação

A API utiliza autenticação baseada em token. O token deve ser gerado no painel administrativo do Django, em:

Auth Token -> Tokens

O token deve ser enviado no header da requisição da seguinte forma:

Authorization: Token <seu_token>

Sem autenticação, a API retorna erro 401 (Unauthorized).

---

Observações

- O banco de dados SQLite é criado automaticamente após a execução das migrations.
- O arquivo db.sqlite3 não é versionado no repositório.
