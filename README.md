# Biblioteca - API REST

API REST para controlar leitores, livros e empréstimos da biblioteca do campus.
Feita com Django, Django REST Framework, PostgreSQL e Docker.

**Aluno:** Enzo Oertel Ferreira Fonseca
**Matrícula:** 202420129

- Repositório no GitHub: https://github.com/oertelenzo/biblioteca
- Imagem no Docker Hub: https://hub.docker.com/r/enzooertel/biblioteca-web

## Como rodar

Pré-requisitos: Git e Docker (com Docker Compose).

1. Clone o repositório:

   ```bash
   git clone https://github.com/oertelenzo/biblioteca.git
   cd biblioteca
   ```

2. Crie o `.env` a partir do exemplo (e troque os valores se quiser):

   ```bash
   cp .env.example .env
   ```

3. Suba os containers:

   ```bash
   docker compose up --build
   ```

4. A API fica disponível em: http://localhost:8000/api/

## Rotas

| Rota | Métodos |
|------|---------|
| `/api/livros/` | GET, POST |
| `/api/livros/<id>/` | GET, PUT, PATCH, DELETE |
| `/api/leitores/` | GET, POST |
| `/api/leitores/<id>/` | GET, PUT, PATCH, DELETE |
| `/api/emprestimos/` | GET, POST (filtro: `?status=EMPRESTADO` ou `?status=DEVOLVIDO`) |
| `/api/emprestimos/<id>/` | GET, PUT, PATCH, DELETE |
| `/api/emprestimos/ativos/` | GET |

Para acessar o Django Admin (http://localhost:8000/admin/), crie um superusuário:

```bash
docker compose exec web python manage.py createsuperuser
```

## Imagem no Docker Hub

```bash
docker pull enzooertel/biblioteca-web:v1
```
