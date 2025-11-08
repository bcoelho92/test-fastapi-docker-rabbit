# test-fastapi-docker-rabbit

# 🗂 Estrutura do projeto
```
├── app/
│   ├── main.py
│   ├── worker.py
│   └── requirements.txt
│
├── Dockerfile
└── docker-compose.yml
```

# Comandos docker

### Rodando tudo - Rabbit - worker - API
docker-compose up --build

### Derrubar tudo
docker-compose down

#### Olhe os logs do worke
docker logs -f fastapi_worker
#### Olhe os logs do API
docker logs -f fastapi_app
#### Olhe os logs do rabbitmq
docker logs -f rabbitmq
#### Veja se esta tudo sendo execultado
docker-compose ps
