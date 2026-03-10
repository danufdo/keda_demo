import pika
import time

#Used to provide connection to rabbitMQ
connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='rabbitmq')
)

#create channel
channel = connection.channel()
channel.queue_declare(queue='hello')

#used to run when publisher job is completed
def callback(ch, method, properties, body):
    print("Received message")
    time.sleep(1)
    ch.basic_ack(delivery_tag=method.delivery_tag)

#register queue and listen on 'hello' callback
channel.basic_consume(queue='hello', on_message_callback=callback)

print("Waiting for messages")
#wait for channel message to return
channel.start_consuming()