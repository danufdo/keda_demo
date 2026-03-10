Below is a **GitHub-ready `README.md`** you can place at the root of your repository. It explains the project, architecture, setup, and how to run the demo step-by-step.

---

# KEDA RabbitMQ Autoscaling Demo

This project demonstrates **event-driven autoscaling in Kubernetes using KEDA and RabbitMQ**.

A worker container consumes messages from a RabbitMQ queue. When a large number of messages are published, **KEDA automatically scales the consumer pods** to process the workload faster.

This project is designed to run locally using **Minikube** and serves as a practical example of **Kubernetes autoscaling based on queue length instead of CPU or memory metrics**.

---

# Architecture Overview

The system consists of four main components:

1. **RabbitMQ**

   * Message broker
   * Stores messages in the `hello` queue

2. **Publisher Job**

   * Publishes **500 messages** to the queue
   * Runs once and exits

3. **Consumer Deployment**

   * Worker containers consume messages
   * Each worker processes **one message per second**

4. **KEDA**

   * Monitors the RabbitMQ queue length
   * Automatically scales consumer pods up or down

---

# Autoscaling Behavior

| Queue Length  | Consumer Pods |
| ------------- | ------------- |
| 0–5           | 1 pod         |
| 50            | ~10 pods      |
| 100+          | ~20 pods      |
| Large backlog | up to 30 pods |

Once the queue is empty, KEDA scales the deployment back down.

---

# Project Structure

```
keda-rabbitmq-demo
│
├── worker
│   ├── app.py
│   ├── Dockerfile
│   │
│   └── publisher
│       ├── publish.py
│       └── Dockerfile
│
├── deploy
│   ├── rabbitmq.yaml
│   ├── consumer-deployment.yaml
│   ├── keda-scaledobject.yaml
│   └── deploy-publisher-job.yaml
│
└── README.md
```

---

# Prerequisites

Install the following tools:

| Tool     | Purpose                  |
| -------- | ------------------------ |
| Docker   | Build container images   |
| Minikube | Local Kubernetes cluster |
| kubectl  | Kubernetes CLI           |
| Helm     | Install KEDA             |

Verify installations:

```bash
docker --version
minikube version
kubectl version --client
helm version
```

---

# Start Kubernetes Cluster

Start Minikube:

```bash
minikube start
```

Verify cluster:

```bash
kubectl get nodes
```

---

# Install KEDA

Add Helm repository:

```bash
helm repo add kedacore https://kedacore.github.io/charts
helm repo update
```

Install KEDA:

```bash
helm install keda kedacore/keda --namespace keda --create-namespace
```

Verify installation:

```bash
kubectl get pods -n keda
```

---

# Build Consumer Image

Navigate to the worker folder:

```bash
cd worker
```

Build the consumer image:

```bash
docker build -t rabbitmq-consumer:latest .
```

Load the image into Minikube:

```bash
minikube image load rabbitmq-consumer:latest
```

---

# Build Publisher Image

Navigate to the publisher folder:

```bash
cd worker/publisher
```

Build the publisher image:

```bash
docker build -t rabbitmq-publisher:latest .
```

Load it into Minikube:

```bash
minikube image load rabbitmq-publisher:latest
```

---

# Deploy RabbitMQ

```bash
kubectl apply -f deploy/rabbitmq.yaml
```

Verify:

```bash
kubectl get pods
```

---

# Deploy Consumer Workers

```bash
kubectl apply -f deploy/consumer-deployment.yaml
```

Check pods:

```bash
kubectl get pods
```

---

# Deploy KEDA Scaler

```bash
kubectl apply -f deploy/keda-scaledobject.yaml
```

Verify:

```bash
kubectl get scaledobject
```

---

# Publish Messages

Run the publisher job:

```bash
kubectl apply -f deploy/deploy-publisher-job.yaml
```

This job publishes **500 messages** to the RabbitMQ queue.

---

# Observe Autoscaling

Watch the deployment scale:

```bash
kubectl get deploy -w
```

Example output:

```
rabbitmq-consumer   1/1
rabbitmq-consumer   5/5
rabbitmq-consumer   12/12
rabbitmq-consumer   30/30
```

---

# Monitor Pods

```bash
kubectl get pods -w
```

You will see pods scaling up as messages are processed.

---

# View Consumer Logs

```bash
kubectl logs -f <consumer-pod>
```

Example:

```
Received message
Received message
Received message
```

---

# Verify Scale Down

After the queue is processed, KEDA scales down the deployment automatically:

```
30 → 10 → 5 → 1
```

Check:

```bash
kubectl get pods
```

---

# RabbitMQ Dashboard (Optional)

Forward the RabbitMQ management UI:

```bash
kubectl port-forward service/rabbitmq 15672:15672
```

Open in browser:

```
http://localhost:15672
```

Login credentials:

```
username: guest
password: guest
```

You can monitor **queue size and message processing** in real time.

---

# Key Concepts Demonstrated

This project showcases:

* Event-Driven Autoscaling
* Kubernetes Deployments
* Kubernetes Jobs
* RabbitMQ message queues
* KEDA ScaledObject configuration
* Horizontal scaling based on queue length

---

# Use Cases

This pattern is commonly used in:

* Background job processing
* Email sending services
* Order processing pipelines
* Data ingestion systems
* Event-driven microservices

---

# Author

DevOps Autoscaling Demo Project
Built using **Kubernetes, RabbitMQ, and KEDA**

---
