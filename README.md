# 🖥️ Vocare Sites

Projeto Django para captação e gerenciamento de orçamentos de clientes da Vocare Sites.

## 🚀 Tecnologias

- [Python 3.11](https://www.python.org/)
- [Django 5](https://www.djangoproject.com/)
- [PostgreSQL 15](https://www.postgresql.org/)
- [Docker](https://www.docker.com/)
- [Gunicorn](https://gunicorn.org/)
- [Decouple](https://github.com/henriquebastos/python-decouple)

## ⚙️ Estrutura de Pastas

```
vocare_sites/
├── core/                # Configurações principais do Django
│   ├── settings/
│   │   ├── base.py
│   │   ├── local.py
│   │   └── production.py
├── orcamentos/          # Aplicação de orçamentos
├── templates/
├── static/
├── media/
├── Dockerfile
├── docker-compose.yml
├── docker-compose.override.yml
├── requirements.txt
├── .env.local
├── .env.production
└── README.md
```

## 🐳 Como rodar com Docker

### 🔧 Desenvolvimento

```bash
docker-compose up --build
```

Acesse: [http://localhost:8000](http://localhost:8000)

> O Django rodará com `DEBUG=True` e autoreload habilitado.

### 🚢 Produção (na VPS)

```bash
docker-compose -f docker-compose.yml up --build
```

> O Gunicorn será usado como servidor WSGI e o `DEBUG=False`.

## 📂 Variáveis de Ambiente

As variáveis são separadas por ambiente. Use os arquivos `.env.local` e `.env.production`.

Exemplo de `.env.local`:

```env
SECRET_KEY=suachavesecreta
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_ENGINE=django.db.backends.postgresql
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432
DJANGO_SETTINGS_MODULE=core.settings.local
```

## 📝 Comandos úteis

Criação do superusuário:

```bash
docker-compose exec web python manage.py createsuperuser
```

Aplicar migrações:

```bash
docker-compose exec web python manage.py migrate
```

Acessar o banco PostgreSQL:

```bash
docker exec -it vocare_sites-db-1 psql -U postgres
```

Listar pacotes Python instalados:

```bash
docker-compose exec web pip freeze
```

---

## 🧩 Módulos

- **Landing Page**: Captação de clientes interessados em sites personalizados.
- **Sistema Web**: Gerenciamento de orçamentos e projetos.
- **Autenticação de Usuários**: Inclusa com painel administrativo completo.

## 📄 Licença

Projeto desenvolvido por Rafael Luz Araújo / Vocare Sites — Todos os direitos reservados.
