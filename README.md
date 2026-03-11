# Projeto Container - Flask + PostgreSQL


## Como configurar o .env

```Insira suas credenciais privadas dentro do arquivo ".env", elas serão referênciadas automaticamente dentro do docker compose!
POSTGRES_USER=
POSTGRES_PASSWORD=
DB_USER=
DB_PASSWORD=

## Como rodar?

```No seu terminal, vá até o caminho onde está seu projeto, e digite o comando "docker compose up --build -d"; O build reconstrói a imagem antes de subir (Essencial quando fizer alguma alteração no código ou no Dockerfile.)!

## Como eu posso ter certeza se funcionou?

```No terminal novamente, digite o comando docker ps, ele mostrará todos seus containers em execução!