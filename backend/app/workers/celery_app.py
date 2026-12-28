from celery import Celery
from app.config import settings
celery_app = Celery("business_automation", broker=settings.redis_url, backend=settings.redis_url)
celery_app.conf.update(task_serializer="json", accept_content=["json"], result_serializer="json", task_track_started=True)

# Import task module for Celery task registration.
import app.workers.workflow_worker  # noqa: E402,F401
