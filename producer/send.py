import pika
import time
import json
import random

# Cấu hình kết nối đến RabbitMQ
# Lưu ý: 'my_rabbitmq' là tên service trong docker-compose
credentials = pika.PlainCredentials('user', 'password')
parameters = pika.ConnectionParameters(
    'my_rabbitmq',
    5672,
    '/',
    credentials
)

def send_orders():
    # Chờ RabbitMQ khởi động
    time.sleep(10)

    try:
        connection = pika.BlockingConnection(parameters)
        channel = connection.channel()

        # 1. Tạo hàng đợi tên là 'order_queue'
        channel.queue_declare(queue='order_queue')

        # 2. Gửi 10 đơn hàng liên tục
        for i in range(1, 11):
            order = {
                "id": i,
                "customer": f"User_{i}",
                "amount": random.randint(100, 500)
            }

            message = json.dumps(order)

            # Gửi tin nhắn
            channel.basic_publish(
                exchange='',
                routing_key='order_queue',
                body=message
            )

            print(f" [x] Sent Order #{i}")
            time.sleep(1)  # Giả lập khách đặt hàng mỗi giây

        connection.close()

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    send_orders()
