import os
from celery import Celery

app = Celery('channelcontroller')
app.autodiscover_tasks()
