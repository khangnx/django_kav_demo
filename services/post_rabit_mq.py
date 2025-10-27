import pika
import json

def send_to_queue(data):
    """
    Gửi dữ liệu lên RabbitMQ queue 'kav_email_queue'
    """
    print("Sent message to queue")
    connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
    channel = connection.channel()
    channel.queue_declare(queue='kav_email_queue', durable=True)

    message = json.dumps(data)
    channel.basic_publish(
        exchange='',
        routing_key='kav_email_queue',
        body=message,
        properties=pika.BasicProperties(delivery_mode=2)  # persistent
    )
    print(f"[x] Sent message to queue: {message}")
    connection.close()
