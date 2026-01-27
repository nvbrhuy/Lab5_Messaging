import pika
import time
import sys

credentials = pika.PlainCredentials('user', 'password')
parameters = pika.ConnectionParameters(
    'my_rabbitmq',
    5672,
    '/',
    credentials
)

def callback(ch, method, properties, body):
    print(f" [x] Received {body.decode()}")

    # GIẢ LẬP XỬ LÝ CHẬM (Kế toán làm việc)
    time.sleep(2)

    print(" [x] Order Processed (Saved to DB)")

    # Quan trọng: Báo cho RabbitMQ biết đã làm xong
    # (Manual Acknowledgment)
    ch.basic_ack(delivery_tag=method.delivery_tag)

def start_consuming():
    time.sleep(10)  # Chờ RabbitMQ

    connection = pika.BlockingConnection(parameters)
    channel = connection.channel()

    channel.queue_declare(queue='order_queue')

    # Chỉ nhận 1 tin nhắn tại một thời điểm (Fair Dispatch)
    channel.basic_qos(prefetch_count=1)

    channel.basic_consume(
        queue='order_queue',
        on_message_callback=callback
    )

    print(' [*] Waiting for orders. To exit press CTRL+C')
    channel.start_consuming()

if __name__ == "__main__":
    start_consuming()
