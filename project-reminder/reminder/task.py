from django.core.mail import send_mail
from django.utils import timezone
from .models import Medicine

def send_medicine_reminders():
    now = timezone.localtime().time()  # only current time
    current_time = now.replace(second=0, microsecond=0)

    medicines = Medicine.objects.all()
    for med in medicines:
        reminder_times = [
            med.reminder_time_1,
            med.reminder_time_2,
            med.reminder_time_3,
        ]
        for rt in reminder_times:
            if rt and rt.hour == current_time.hour and rt.minute == current_time.minute:
                try:
                    send_mail(
                        subject=f"Medicine Reminder: {med.name}",
                        message=f"Hi! Time to take your medicine: {med.name}\n\nDescription: {med.description}",
                        from_email="nanmarannanmaran8@gmail.com",  # replace
                        recipient_list=[med.email],
                        fail_silently=False,
                    )
                    print(f"[Reminder Sent] {med.name} → {med.email} at {rt.strftime('%I:%M %p')}")
                except Exception as e:
                    print(f"[Error Sending Reminder] {med.name}: {e}")
