from django.contrib import admin
from .models import (
    User,
    Company,
    Researcher,
    BugReport,
    Message,
    Notification,
    PaymentBounty,
)

# ✅ Register your models here
admin.site.register(User)
admin.site.register(Company)
admin.site.register(Researcher)
admin.site.register(BugReport)
admin.site.register(Message)
admin.site.register(Notification)
admin.site.register(PaymentBounty)
