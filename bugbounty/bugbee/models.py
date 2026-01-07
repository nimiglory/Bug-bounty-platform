from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError



# ✅ Custom User Model with Role Field
class User(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('company', 'Company'),
        ('researcher', 'Researcher'),
        ('security_team', 'Security Team'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='researcher')

    def __str__(self):
        return f"{self.username} ({self.role})"


# ✅ COMPANY INFO
class Company(models.Model):
    user = models.OneToOneField('User', on_delete=models.CASCADE, limit_choices_to={'role': 'company'})
    company_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    website = models.URLField(blank=True)

    def __str__(self):
        return self.company_name


# ✅ RESEARCHER INFO
class Researcher(models.Model):
    user = models.OneToOneField('User', on_delete=models.CASCADE, limit_choices_to={'role': 'researcher'})
    bio = models.TextField(blank=True)
    skills = models.CharField(
        max_length=50,
        choices=[
            ('Beginner', 'Beginner'),
            ('Intermediate', 'Intermediate'),
            ('Expert', 'Expert'),
        ],
        default='Beginner'
    )

    def __str__(self):
        return self.user.username

class BugReport(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
        ('Rejected', 'Rejected'),
    ]

    VULNERABILITY_TYPES = [
        # Web Application Vulnerabilities
        ('SQLi', 'SQL Injection'),
        ('XSS', 'Cross-Site Scripting'),
        ('CSRF', 'Cross-Site Request Forgery'),
        ('RCE', 'Remote Code Execution'),
        ('IDOR', 'Insecure Direct Object Reference'),
        ('SSRF', 'Server-Side Request Forgery'),
        ('LFI', 'Local File Inclusion'),
        ('RFI', 'Remote File Inclusion'),
        ('CommandInjection', 'Command Injection'),
        ('PathTraversal', 'Path Traversal'),
        ('OpenRedirect', 'Open Redirect'),
        ('AuthenticationBypass', 'Authentication Bypass'),
        ('AuthorizationBypass', 'Authorization Bypass'),
        ('BrokenAccessControl', 'Broken Access Control'),
        ('InsecureDeserialization', 'Insecure Deserialization'),
        ('XXE', 'XML External Entity Injection'),
        ('BusinessLogic', 'Business Logic Flaw'),

        # Configuration / Security Misconfigurations
        ('SecurityMisconfiguration', 'Security Misconfiguration'),
        ('SensitiveDataExposure', 'Sensitive Data Exposure'),
        ('UnrestrictedFileUpload', 'Unrestricted File Upload'),
        ('InformationDisclosure', 'Information Disclosure'),
        ('DirectoryListing', 'Directory Listing Enabled'),

        # Authentication / Session Issues
        ('WeakPasswordPolicy', 'Weak Password Policy'),
        ('SessionFixation', 'Session Fixation'),
        ('TokenLeakage', 'Token Leakage'),
        ('JWTWeakness', 'JWT Weakness'),
        ('OAuthMisconfiguration', 'OAuth Misconfiguration'),

        # Server & Infrastructure Issues
        ('OpenPortExposure', 'Open Port Exposure'),
        ('DefaultCredentials', 'Default Credentials'),
        ('MisconfiguredS3', 'Misconfigured Cloud Storage (e.g., S3)'),
        ('CORSMisconfiguration', 'CORS Misconfiguration'),
        ('SubdomainTakeover', 'Subdomain Takeover'),
        ('DNSMisconfiguration', 'DNS Misconfiguration'),

        # Mobile / API / Network
        ('APIBrokenAuth', 'API Broken Authentication'),
        ('APIBrokenAccess', 'API Broken Access Control'),
        ('InsecureDataStorage', 'Insecure Data Storage'),
        ('InsecureCommunication', 'Insecure Communication'),
        ('HardcodedCredentials', 'Hardcoded Credentials'),

        # Miscellaneous
        ('DenialOfService', 'Denial of Service (DoS)'),
        ('PrivilegeEscalation', 'Privilege Escalation'),
        ('LogicError', 'Logic Error'),
        ('Other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    severity = models.CharField(
        max_length=50,
        choices=[
            ('Low', 'Low'),
            ('Medium', 'Medium'),
            ('High', 'High'),
            ('Critical', 'Critical'),
        ]
    )
    vulnerability_type = models.CharField(max_length=100, choices=VULNERABILITY_TYPES, default='Other')
    company = models.ForeignKey('Company', on_delete=models.CASCADE)
    researcher = models.ForeignKey('Researcher', on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if self.pk:
            old = BugReport.objects.get(pk=self.pk)
            allowed_transitions = {
                'Pending': ['Confirmed', 'Rejected'],
                'Confirmed': ['In Progress', 'Rejected'],
                'In Progress': ['Resolved', 'Rejected'],
                'Resolved': [],
                'Rejected': [],
            }
            if self.status != old.status:
                allowed = allowed_transitions.get(old.status, [])
                if self.status not in allowed:
                    raise ValidationError(f"Invalid status transition from '{old.status}' to '{self.status}'")
        super().save(*args, **kwargs)

# ✅ MESSAGE INFO
class Message(models.Model):
    sender = models.ForeignKey('User', on_delete=models.CASCADE, related_name='sent_messages')
    recipient = models.ForeignKey('User', on_delete=models.CASCADE, related_name='received_messages')
    content = models.TextField()
    date_received = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"Message from {self.sender.username} to {self.recipient.username}"


# ✅ NOTIFICATION INFO
class Notification(models.Model):
    user = models.ForeignKey('User', on_delete=models.CASCADE)
    message = models.CharField(max_length=255)
    message_read = models.BooleanField(default=False)
    time_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.user.username}: {self.message}"


# ✅ PAYMENT / BOUNTY INFO
class PaymentBounty(models.Model):
    bug_report = models.ForeignKey('BugReport', on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid = models.BooleanField(default=False)
    rewarded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment of ${self.amount} for {self.bug_report.title}"
