---
name: dapr-component-generator
description: "Generate Dapr component YAML configurations for pub/sub, state management, bindings, and secrets. Supports Kafka, PostgreSQL, and Kubernetes secrets. Use when integrating Dapr runtime."
allowed-tools:
  - Read
  - Write
  - Edit
---

# Dapr Component Generator Skill

## What This Does
Provides templates for configuring Dapr components to abstract infrastructure from application code.

## When to Use This
- Setting up Kafka pub/sub
- Configuring state management
- Creating scheduled bindings
- Managing secrets

## Component Structure
```
dapr/
├── components/
│   ├── pubsub-kafka.yaml
│   ├── statestore-postgresql.yaml
│   ├── binding-cron.yaml
│   └── secretstore-kubernetes.yaml
└── config/
    └── config.yaml
```

## Templates

### Pub/Sub - Kafka
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: kafka-pubsub
  namespace: default
spec:
  type: pubsub.kafka
  version: v1
  metadata:
    # Broker configuration
    - name: brokers
      value: "kafka:9092"
    # Consumer group
    - name: consumerGroup
      value: "todo-service"
    # Authentication (if required)
    - name: authType
      value: "none"  # or "password", "mtls", "oidc"
    # For Redpanda Cloud
    # - name: authType
    #   value: "password"
    # - name: saslUsername
    #   secretKeyRef:
    #     name: kafka-secrets
    #     key: username
    # - name: saslPassword
    #   secretKeyRef:
    #     name: kafka-secrets
    #     key: password
```

### State Store - PostgreSQL
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: statestore
  namespace: default
spec:
  type: state.postgresql
  version: v1
  metadata:
    - name: connectionString
      secretKeyRef:
        name: todo-secrets
        key: database-url
    - name: tableName
      value: "dapr_state"
    - name: keyPrefix
      value: "todo"
    - name: actorStateStore
      value: "false"
```

### Binding - Cron (for Reminders)
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: reminder-cron
  namespace: default
spec:
  type: bindings.cron
  version: v1
  metadata:
    - name: schedule
      value: "*/5 * * * *"  # Every 5 minutes
    - name: direction
      value: "input"
```

### Secret Store - Kubernetes
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: kubernetes-secrets
  namespace: default
spec:
  type: secretstores.kubernetes
  version: v1
  metadata: []
```

### Dapr Configuration
```yaml
apiVersion: dapr.io/v1alpha1
kind: Configuration
metadata:
  name: todo-config
  namespace: default
spec:
  tracing:
    samplingRate: "1"
    zipkin:
      endpointAddress: "http://zipkin:9411/api/v2/spans"
  metric:
    enabled: true
  logging:
    apiLogging:
      enabled: true
      obfuscateURLs: false
```

## Application Integration

### Pub/Sub in Python
```python
import httpx
from fastapi import FastAPI

app = FastAPI()
DAPR_URL = "http://localhost:3500"

# Publish event
async def publish_event(topic: str, data: dict):
    async with httpx.AsyncClient() as client:
        await client.post(
            f"{DAPR_URL}/v1.0/publish/kafka-pubsub/{topic}",
            json=data,
        )

# Subscribe to events (Dapr calls this endpoint)
@app.post("/task-events")
async def handle_task_event(event: dict):
    event_type = event.get("event_type")
    task_id = event.get("task_id")
    # Process event
    return {"status": "ok"}

# Subscribe configuration (dapr.io/subscribe annotation)
@app.get("/dapr/subscribe")
async def subscribe():
    return [
        {
            "pubsubname": "kafka-pubsub",
            "topic": "task-events",
            "route": "/task-events",
        }
    ]
```

### State Management in Python
```python
import httpx

DAPR_URL = "http://localhost:3500"
STORE_NAME = "statestore"

async def save_state(key: str, value: dict):
    async with httpx.AsyncClient() as client:
        await client.post(
            f"{DAPR_URL}/v1.0/state/{STORE_NAME}",
            json=[{"key": key, "value": value}],
        )

async def get_state(key: str) -> dict | None:
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{DAPR_URL}/v1.0/state/{STORE_NAME}/{key}"
        )
        if response.status_code == 200:
            return response.json()
        return None

async def delete_state(key: str):
    async with httpx.AsyncClient() as client:
        await client.delete(
            f"{DAPR_URL}/v1.0/state/{STORE_NAME}/{key}"
        )
```

### Secrets in Python
```python
import httpx

DAPR_URL = "http://localhost:3500"

async def get_secret(store: str, secret_name: str) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{DAPR_URL}/v1.0/secrets/{store}/{secret_name}"
        )
        return response.json()

# Usage
secrets = await get_secret("kubernetes-secrets", "openai-api-key")
api_key = secrets["openai-api-key"]
```

### Cron Binding Handler
```python
@app.post("/reminder-cron")
async def check_reminders():
    """Dapr calls this on schedule."""
    # Check for due tasks and send reminders
    pass
```

## Deployment Annotations
```yaml
# In Kubernetes deployment
spec:
  template:
    metadata:
      annotations:
        dapr.io/enabled: "true"
        dapr.io/app-id: "todo-backend"
        dapr.io/app-port: "8000"
        dapr.io/config: "todo-config"
```

## Conventions
- Use secret references, not inline values
- One component per file
- Namespace-aware configurations
- Environment-specific values files
