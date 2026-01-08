from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework.permissions import AllowAny
from rest_framework import viewsets, permissions, generics, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .permissions import IsAdmin, IsResearcher
from .models import BugReport
from .serializers import (
    BugReportSerializer,
    BugReportAdminUpdateSerializer,
    ResearcherSignupSerializer,
    CompanySignupSerializer
)
from bugbee.tasks import send_bug_report_email


# =========================
# Custom JWT Token Serializer
# =========================
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        data['role'] = self.user.role

        if self.user.role == 'researcher':
            profile = getattr(self.user, 'researcher_profile', None)
            data['profile'] = {'bio': getattr(profile, 'bio', '') if profile else ''}
        elif self.user.role == 'company':
            profile = getattr(self.user, 'company_profile', None)
            data['profile'] = {'company_name': getattr(profile, 'company_name', '') if profile else ''}

        return data


class CustomTokenObtainPairView(TokenObtainPairView):
    permission_classes = [AllowAny]
    serializer_class = CustomTokenObtainPairSerializer


# =========================
# BugReport ViewSet
# =========================
class BugReportViewSet(viewsets.ModelViewSet):

    def get_serializer_class(self):
        """Use Admin serializer for updates, otherwise standard serializer"""
        if self.request.user.role in ['admin', 'company'] and self.action in ['update', 'partial_update']:
            return BugReportAdminUpdateSerializer
        return BugReportSerializer

    def get_permissions(self):
        """Assign permissions based on action and role"""
        if self.action == 'create':
            return [IsResearcher()]  # only researchers can create
        elif self.action in ['update', 'partial_update']:
            # Allow admin or company to update status
            return [permissions.IsAuthenticated()]
        elif self.action == 'destroy':
            return [IsAdmin()]  # only admin can delete
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        """Filter bug reports based on user role"""
        user = self.request.user

        if user.role == 'researcher':
            return BugReport.objects.filter(researcher=user.researcher)
        elif user.role == 'company':
            return BugReport.objects.filter(company=user.company)
        elif user.role == 'admin':
            return BugReport.objects.all()
        return BugReport.objects.none()

    def perform_create(self, serializer):
        """Automatically assign researcher for new bug report"""
        user = self.request.user
        if user.role == 'researcher':
            serializer.save(researcher=user.researcher)
        else:
            serializer.save()

    @action(detail=False, methods=['get'], url_path='vulnerability-types')
    def vulnerability_types(self, request):
        """Return all vulnerability types"""
        types = [v[0] for v in BugReport.VULNERABILITY_TYPES]
        return Response({'vulnerability_types': types})


# =========================
# Signup Views
# =========================
class ResearcherSignupView(generics.CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = ResearcherSignupSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message": "Researcher account created successfully"},
            status=status.HTTP_201_CREATED
        )


class CompanySignupView(generics.CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = CompanySignupSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message": "Company account created successfully"},
            status=status.HTTP_201_CREATED
        )

