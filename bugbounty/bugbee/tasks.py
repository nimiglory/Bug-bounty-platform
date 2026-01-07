from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_bug_report_email(report_id):
    # logic to fetch report and send email
    send_mail(
        'New Bug Report Submitted',
        f'Report ID: {report_id} has been submitted.',
        'from@example.com',
        ['admin@example.com']
    )
    return f'Email sent for report {report_id}'
