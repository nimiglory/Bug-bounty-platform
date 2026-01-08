# from rest_framework import serializers
# from django.contrib.auth import get_user_model
# from .models import Researcher, Company, BugReport

# User = get_user_model()

# class ResearcherSignupSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True)

#     class Meta:
#         model = User
#         fields = ('username', 'email', 'password', 'role')

#     def create(self, validated_data):
#         # Force role to researcher
#         validated_data['role'] = 'researcher'

#         user = User.objects.create_user(
#             username=validated_data['username'],
#             email=validated_data.get('email'),
#             password=validated_data['password'],
#             role=validated_data['role']
#         )
#         # Create the Researcher profile linked to this user
#         Researcher.objects.create(user=user)
#         return user

# class CompanySignupSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True)
#     company_name = serializers.CharField(write_only=True)

#     class Meta:
#         model = User
#         fields = ('username', 'email', 'password', 'role', 'company_name')

#     def create(self, validated_data):
#         # Extract company name, set role to admin
#         company_name = validated_data.pop('company_name')
#         validated_data['role'] = 'admin'

#         user = User.objects.create_user(
#             username=validated_data['username'],
#             email=validated_data.get('email'),
#             password=validated_data['password'],
#             role=validated_data['role']
#         )
#         # Create the Company profile linked to this user
#         Company.objects.create(user=user, company_name=company_name)
#         return user

# # class BugReportSerializer(serializers.ModelSerializer):
# #     class Meta:
# #         model = BugReport
# #         fields = '__all__'
# #         read_only_fields = ['status', 'created_at', 'updated_at']


# class BugReportAdminUpdateSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = BugReport
#         fields = '__all__'  # or specify fields explicitly


# class BugReportSerializer(serializers.ModelSerializer):
#     vulnerability_type_display = serializers.CharField(
#         source='get_vulnerability_type_display', read_only=True
#     )

#     class Meta:
#         model = BugReport
#         fields = '__all__'
#         read_only_fields = ['created_at']

#     def validate_status(self, value):
#         """
#         Validate that bug status follows allowed transitions.
#         """
#         if not self.instance:
#             # New bug report must always start as 'Pending'
#             if value != 'Pending':
#                 raise serializers.ValidationError("New reports must have status 'Pending'.")
#         else:
#             old_status = self.instance.status
#             allowed_transitions = {
#                 'Pending': ['Confirmed', 'Rejected'],
#                 'Confirmed': ['In Progress', 'Rejected'],
#                 'In Progress': ['Resolved', 'Rejected'],
#                 'Resolved': [],
#                 'Rejected': [],
#             }

#             if value != old_status and value not in allowed_transitions.get(old_status, []):
#                 raise serializers.ValidationError(
#                     f"Invalid status transition from '{old_status}' to '{value}'."
#                 )
#         return value

from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Researcher, Company, BugReport

User = get_user_model()


class ResearcherSignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'role')

    def create(self, validated_data):
        # Force role to researcher
        validated_data['role'] = 'researcher'

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password'],
            role=validated_data['role']
        )
        # Create the Researcher profile linked to this user
        Researcher.objects.create(user=user)
        return user


class CompanySignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    company_name = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'role', 'company_name')

    def create(self, validated_data):
        # Extract company name, set role to 'company' (not 'admin')
        company_name = validated_data.pop('company_name')
        validated_data['role'] = 'company'  # ✅ CHANGED: was 'admin', now 'company'

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password'],
            role=validated_data['role']
        )
        # Create the Company profile linked to this user
        Company.objects.create(user=user, company_name=company_name)
        return user


class BugReportSerializer(serializers.ModelSerializer):
    vulnerability_type_display = serializers.CharField(
        source='get_vulnerability_type_display', read_only=True
    )
    # ✅ ADDED: Make these fields read-only so they're auto-assigned
    researcher = serializers.PrimaryKeyRelatedField(read_only=True)
    company = serializers.PrimaryKeyRelatedField(queryset=Company.objects.all())

    class Meta:
        model = BugReport
        fields = [
            'id',
            'title',
            'description',
            'severity',
            'vulnerability_type',
            'vulnerability_type_display',
            'company',
            'researcher',
            'status',
            'created_at'
        ]
        # ✅ ADDED: These fields should be read-only
        read_only_fields = ['id', 'created_at', 'researcher', 'status']

    def validate_status(self, value):
        """
        Only allow 'Pending' for new bug reports.
        Status transitions are handled by admin updates.
        """
        if not self.instance:
            # ✅ CHANGED: Simplified - new reports must be Pending
            if value != 'Pending':
                raise serializers.ValidationError("New reports must have status 'Pending'.")
        return value


class BugReportAdminUpdateSerializer(serializers.ModelSerializer):
    """
    Admin/Company users can update status and other fields.
    """
    vulnerability_type_display = serializers.CharField(
        source='get_vulnerability_type_display', read_only=True
    )

    class Meta:
        model = BugReport
        fields = [
            'id',
            'title',
            'description',
            'severity',
            'vulnerability_type',
            'vulnerability_type_display',
            'company',
            'researcher',
            'status',
            'created_at'
        ]
        # ✅ ADDED: Admin can update status, but not researcher or timestamps
        read_only_fields = ['id', 'created_at', 'researcher', 'company']

    def validate_status(self, value):
        """
        Validate that bug status follows allowed transitions.
        """
        if self.instance:
            old_status = self.instance.status
            allowed_transitions = {
                'Pending': ['Confirmed', 'Rejected'],
                'Confirmed': ['In Progress', 'Rejected'],
                'In Progress': ['Resolved', 'Rejected'],
                'Resolved': [],
                'Rejected': [],
            }

            if value != old_status and value not in allowed_transitions.get(old_status, []):
                raise serializers.ValidationError(
                    f"Invalid status transition from '{old_status}' to '{value}'."
                )
        return value