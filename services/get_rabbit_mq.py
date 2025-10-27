import pika
import json
import time
import sys
import os

# Đảm bảo import được tasks
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tasks.register_send_mail import send_email_task

def callback(ch, method, properties, body):
    try:
        data = json.loads(body)
        print(f"[x] Received message: {data}")
        # Gọi Celery task để gửi email
        send_email_task.delay(data['email'], data['subject'], data['body'])
        ch.basic_ack(delivery_tag=method.delivery_tag)
    except Exception as e:
        print(f"[!] Error processing message: {e}")
        ch.basic_nack(delivery_tag=method.delivery_tag)

def start_consumer():
    """
    Lắng nghe queue 'kav_email_queue' và xử lý message
    """
    print("Start get message to queue")

    # Retry logic nếu RabbitMQ chưa sẵn sàng
    while True:
        try:
            connection = pika.BlockingConnection(pika.ConnectionParameters(host='rabbitmq'))
            break
        except pika.exceptions.AMQPConnectionError:
            print("[!] RabbitMQ chưa sẵn sàng, thử lại sau 5s...")
            time.sleep(5)

    channel = connection.channel()
    channel.queue_declare(queue='kav_email_queue', durable=True)
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue='kav_email_queue', on_message_callback=callback)
    print(" [*] Waiting for messages. To exit press CTRL+C")
    channel.start_consuming()

if __name__ == "__main__":
    start_consumer()