import os
from celery import Celery

broker = os.getenv('CELERY_BROKER_URL', os.getenv('REDIS_URL', 'redis://redis:6379/0'))
backend = os.getenv('CELERY_RESULT_BACKEND', broker)

celery = Celery('app_worker', broker=broker, backend=backend)

# Example configuration; tune for production
celery.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)


@celery.task(name='app.tasks.echo')
def echo(value):
    return {'echo': value}
