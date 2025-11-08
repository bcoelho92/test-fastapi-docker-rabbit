import pika
import json
import time
import sys

RABBITMQ_HOST = "rabbitmq"

def conectar():
    while True:
        try:
            print("[WORKER] Tentando conectar ao RabbitMQ...")
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(host=RABBITMQ_HOST, heartbeat=600, blocked_connection_timeout=300)
            )
            print("[WORKER] Conectado com sucesso!")
            return connection
        except pika.exceptions.AMQPConnectionError as e:
            print(f"[WORKER] Erro ao conectar: {e}. Tentando novamente em 5s...", flush=True)
            time.sleep(5)

def callback(ch, method, properties, body):
    dados = json.loads(body)
    print(f"[WORKER] Mensagem recebida: {dados['texto']}", flush=True)
    time.sleep(2)
    print("[WORKER] Processamento concluído!", flush=True)

def main():
    connection = conectar()
    channel = connection.channel()
    channel.queue_declare(queue="fila_exemplo")

    channel.basic_consume(queue="fila_exemplo", on_message_callback=callback, auto_ack=True)
    print("[WORKER] Aguardando mensagens...", flush=True)

    try:
        channel.start_consuming()
    except KeyboardInterrupt:
        print("[WORKER] Encerrando...")
        connection.close()
        sys.exit(0)

if __name__ == "__main__":
    main()
