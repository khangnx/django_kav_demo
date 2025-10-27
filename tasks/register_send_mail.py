from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_email_task(email, subject, body):
    """
    Task gửi email sử dụng Django send_mail
    """
    print(f"[x] Sending email to {email}")
    send_mail(subject, body, 'noreply@example.com', [email])
    print(f"[x] Email sent to {email}")