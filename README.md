# Biblioteca

Nome: Enzo Oertel Ferreira Fonseca
Matrícula: 202420129

GitHub: https://github.com/oertelenzo/biblioteca
Docker Hub: https://hub.docker.com/r/enzooertel/biblioteca-web

## Como rodar

1. Clonar o repositório:
git clone https://github.com/oertelenzo/biblioteca.git
cd biblioteca

2. Criar o .env a partir do exemplo:
cp .env.example .env

3. Subir com o docker compose:
docker compose up --build

4. A API fica em http://localhost:8000/api/

## Imagem no Docker Hub

docker pull enzooertel/biblioteca-web:v1
