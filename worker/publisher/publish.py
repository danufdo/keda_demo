import pika

# Connect to RabbitMQ
connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='rabbitmq')
)
channel = connection.channel()

# Declare queue
channel.queue_declare(queue='hello')

# Publish 500 messages
for i in range(500):
    channel.basic_publish(exchange='', routing_key='hello', body='msg')

print("Published 500 messages")