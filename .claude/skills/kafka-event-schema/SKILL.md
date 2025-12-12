---
name: kafka-event-schema
description: "Define Kafka event schemas, topic configurations, and Python producer/consumer code. Works with Redpanda Cloud and self-hosted Kafka. Use when implementing event-driven architecture."
allowed-tools:
  - Read
  - Write
  - Edit
---

# Kafka Event Schema Skill

## What This Does
Provides templates for defining Kafka events, topics, and Python producer/consumer implementations for event-driven architecture.

## When to Use This
- Defining event schemas
- Creating Kafka producers
- Implementing event consumers
- Setting up Redpanda Cloud

## Event Schemas

### Base Event Schema
```python
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Any, Optional
from enum import Enum

class EventType(str, Enum):
    TASK_CREATED = "task.created"
    TASK_UPDATED = "task.updated"
    TASK_COMPLETED = "task.completed"
    TASK_DELETED = "task.deleted"
    REMINDER_DUE = "reminder.due"

class BaseEvent(BaseModel):
    event_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    event_type: EventType
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    user_id: str
    correlation_id: Optional[str] = None

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
```

### Task Events
```python
class TaskData(BaseModel):
    task_id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    due_date: Optional[datetime] = None

class TaskCreatedEvent(BaseEvent):
    event_type: EventType = EventType.TASK_CREATED
    data: TaskData

class TaskUpdatedEvent(BaseEvent):
    event_type: EventType = EventType.TASK_UPDATED
    data: TaskData
    changes: dict  # Fields that changed

class TaskCompletedEvent(BaseEvent):
    event_type: EventType = EventType.TASK_COMPLETED
    data: TaskData

class TaskDeletedEvent(BaseEvent):
    event_type: EventType = EventType.TASK_DELETED
    task_id: int
    title: str  # For audit purposes
```

### Reminder Events
```python
class ReminderDueEvent(BaseEvent):
    event_type: EventType = EventType.REMINDER_DUE
    task_id: int
    title: str
    due_at: datetime
    notification_channel: str = "push"  # push, email, sms
```

## Topic Configuration

### Topic Naming Convention
```
todo.{domain}.{event-type}

Examples:
- todo.tasks.created
- todo.tasks.updated
- todo.reminders.due
```

### Topics for Todo App
| Topic | Producer | Consumer | Purpose |
|-------|----------|----------|---------|
| todo.task-events | Backend API | Audit Service, Recurring Task Service | All task CRUD |
| todo.reminders | Scheduler | Notification Service | Due date reminders |
| todo.task-updates | Backend API | WebSocket Service | Real-time sync |

## Producer Implementation

### Kafka Producer (with kafka-python)
```python
from kafka import KafkaProducer
from kafka.errors import KafkaError
import json
import os
from typing import Optional
from events import BaseEvent

class EventProducer:
    def __init__(self):
        self.producer = KafkaProducer(
            bootstrap_servers=os.getenv("KAFKA_BROKERS", "localhost:9092"),
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            key_serializer=lambda k: k.encode('utf-8') if k else None,
            acks='all',
            retries=3,
        )

    def publish(
        self,
        topic: str,
        event: BaseEvent,
        key: Optional[str] = None
    ) -> bool:
        try:
            future = self.producer.send(
                topic,
                key=key or event.user_id,
                value=event.model_dump(),
            )
            future.get(timeout=10)
            return True
        except KafkaError as e:
            print(f"Failed to publish event: {e}")
            return False

    def close(self):
        self.producer.flush()
        self.producer.close()

# Usage
producer = EventProducer()
event = TaskCreatedEvent(
    user_id="user123",
    data=TaskData(task_id=1, title="Buy groceries")
)
producer.publish("todo.task-events", event)
```

### Async Producer (with aiokafka)
```python
from aiokafka import AIOKafkaProducer
import json
import os

class AsyncEventProducer:
    def __init__(self):
        self.producer: Optional[AIOKafkaProducer] = None

    async def start(self):
        self.producer = AIOKafkaProducer(
            bootstrap_servers=os.getenv("KAFKA_BROKERS", "localhost:9092"),
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
        )
        await self.producer.start()

    async def stop(self):
        if self.producer:
            await self.producer.stop()

    async def publish(self, topic: str, event: BaseEvent):
        if not self.producer:
            raise RuntimeError("Producer not started")
        await self.producer.send_and_wait(
            topic,
            value=event.model_dump(),
        )

# FastAPI integration
from contextlib import asynccontextmanager

producer = AsyncEventProducer()

@asynccontextmanager
async def lifespan(app):
    await producer.start()
    yield
    await producer.stop()
```

## Consumer Implementation

### Kafka Consumer
```python
from kafka import KafkaConsumer
import json
import os
from events import TaskCreatedEvent, TaskCompletedEvent

class EventConsumer:
    def __init__(self, topics: list[str], group_id: str):
        self.consumer = KafkaConsumer(
            *topics,
            bootstrap_servers=os.getenv("KAFKA_BROKERS", "localhost:9092"),
            group_id=group_id,
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            auto_offset_reset='earliest',
            enable_auto_commit=True,
        )

    def process(self):
        for message in self.consumer:
            event_data = message.value
            event_type = event_data.get("event_type")

            if event_type == "task.created":
                self.handle_task_created(event_data)
            elif event_type == "task.completed":
                self.handle_task_completed(event_data)

    def handle_task_created(self, event_data: dict):
        print(f"Task created: {event_data}")

    def handle_task_completed(self, event_data: dict):
        print(f"Task completed: {event_data}")

# Usage
consumer = EventConsumer(
    topics=["todo.task-events"],
    group_id="audit-service"
)
consumer.process()
```

## Redpanda Cloud Configuration
```python
# For Redpanda Cloud (Kafka-compatible)
producer = KafkaProducer(
    bootstrap_servers="YOUR-CLUSTER.cloud.redpanda.com:9092",
    security_protocol="SASL_SSL",
    sasl_mechanism="SCRAM-SHA-256",
    sasl_plain_username=os.getenv("REDPANDA_USERNAME"),
    sasl_plain_password=os.getenv("REDPANDA_PASSWORD"),
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
)
```

## Local Development with Redpanda
```yaml
# docker-compose.redpanda.yml
services:
  redpanda:
    image: redpandadata/redpanda:latest
    command:
      - redpanda start
      - --smp 1
      - --memory 512M
      - --overprovisioned
      - --kafka-addr PLAINTEXT://0.0.0.0:9092
      - --advertise-kafka-addr PLAINTEXT://localhost:9092
    ports:
      - "9092:9092"
      - "8081:8081"  # Schema Registry
      - "8082:8082"  # REST Proxy
```

## Conventions
- Events are immutable facts
- Include correlation_id for tracing
- Use Pydantic for schema validation
- Serialize to JSON
- Key by user_id for partitioning
