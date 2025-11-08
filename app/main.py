from fastapi import FastAPI
import pika
import json

app = FastAPI()

RABBITMQ_HOST = "rabbitmq"  # nome do serviço no docker-compose

@app.get("/")
def root():
    return {"mensagem": "API FastAPI com RabbitMQ!"}

@app.post("/enviar/{texto}")
def enviar_mensagem(texto: str):
    # Conecta ao RabbitMQ
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()

    # Garante que a fila existe
    channel.queue_declare(queue="fila_exemplo")

    # Envia a mensagem
    mensagem = {"texto": texto}
    channel.basic_publish(
        exchange="",
        routing_key="fila_exemplo",
        body=json.dumps(mensagem)
    )

    connection.close()
    return {"status": "mensagem enviada", "conteúdo": mensagem}
