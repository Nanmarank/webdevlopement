from apscheduler.schedulers.background import BackgroundScheduler
from django_apscheduler.jobstores import DjangoJobStore, register_events, register_job
from .task import send_medicine_reminders

scheduler = BackgroundScheduler()
scheduler.add_jobstore(DjangoJobStore(), "default")


# ✅ Job must be defined at module level, not inside start()
@register_job(
    scheduler,
    "interval",
    minutes=1,
    id="medicine_reminder",
    replace_existing=True,
    jobstore="default",
)
def medicine_reminder_job():
    send_medicine_reminders()


def start():
    if not scheduler.running:
        register_events(scheduler)
        scheduler.start()
