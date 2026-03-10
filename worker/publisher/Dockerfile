# Base image
FROM python:3.10

WORKDIR /app

# Install pika
RUN pip install pika

# Copy publisher code
COPY publish.py .

# Run the publisher
CMD ["python", "publish.py"]