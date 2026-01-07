# # # # from rest_framework_simplejwt.views import TokenObtainPairView
# # # # from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
# # # # from rest_framework.permissions import AllowAny
# # # # from rest_framework import viewsets, permissions
# # # # from .permissions import IsAdmin, IsResearcher
# # # # from .models import BugReport
# # # # from .serializers import BugReportSerializer, BugReportAdminUpdateSerializer, ResearcherSignupSerializer, CompanySignupSerializer
# # # # from rest_framework.decorators import action
# # # # from rest_framework.response import Response
# # # # from rest_framework import generics, status
# # # # from rest_framework.response import Response




# # # # class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
# # # #     def validate(self, attrs):
# # # #         data = super().validate(attrs)
# # # #         data['role'] = self.user.role

# # # #         if self.user.role == 'researcher':
# # # #             profile = getattr(self.user, 'researcher_profile', None)
# # # #             data['profile'] = {'bio': profile.bio if profile else ''}
# # # #         else:
# # # #             profile = getattr(self.user, 'company_profile', None)
# # # #             data['profile'] = {'company_name': profile.company_name if profile else ''}
# # # #         return data

# # # # class CustomTokenObtainPairView(TokenObtainPairView):
# # # #     permission_classes = [AllowAny]
# # # #     serializer_class = CustomTokenObtainPairSerializer


# # # # class BugReportViewSet(viewsets.ModelViewSet):
# # # #     queryset = BugReport.objects.all()

# # # #     def get_serializer_class(self):
# # # #         if self.request.user.role == 'admin':
# # # #             return BugReportAdminUpdateSerializer
# # # #         return BugReportSerializer

# # # #     def get_permissions(self):
# # # #         if self.action == 'create':
# # # #             return [IsResearcher()]
# # # #         elif self.action in ['update', 'partial_update', 'destroy']:
# # # #             return [IsAdmin()]
# # # #         return [permissions.IsAuthenticated()]

# # # #     def get_queryset(self):
# # # #         user = self.request.user
# # # #         if user.role == 'researcher':
# # # #             return BugReport.objects.filter(researcher=user.researcher_profile)
# # # #         elif user.role == 'admin':
# # # #             return BugReport.objects.filter(company=user.company_profile)
# # # #         return BugReport.objects.none()

# # # #     @action(detail=False, methods=['get'], url_path='vulnerability-types')
# # # #     def vulnerability_types(self, request):
# # # #         types = [v[0] for v in BugReport.VULNERABILITY_TYPES]
# # # #         return Response({'vulnerability_types': types})


# # # # class ResearcherSignupView(generics.CreateAPIView):
# # # #     serializer_class = ResearcherSignupSerializer

# # # #     def post(self, request, *args, **kwargs):
# # # #         serializer = self.get_serializer(data=request.data)
# # # #         serializer.is_valid(raise_exception=True)
# # # #         serializer.save()
# # # #         return Response({"message": "Researcher account created successfully"}, status=status.HTTP_201_CREATED)

# # # # class CompanySignupView(generics.CreateAPIView):
# # # #     serializer_class = CompanySignupSerializer

# # # #     def post(self, request, *args, **kwargs):
# # # #         serializer = self.get_serializer(data=request.data)
# # # #         serializer.is_valid(raise_exception=True)
# # # #         serializer.save()
# # # #         return Response({"message": "Company account created successfully"}, status=status.HTTP_201_CREATED)


# # # from rest_framework_simplejwt.views import TokenObtainPairView
# # # from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
# # # from rest_framework.permissions import AllowAny
# # # from rest_framework import viewsets, permissions
# # # from .permissions import IsAdmin, IsResearcher
# # # from .models import BugReport
# # # from .serializers import (
# # #     BugReportSerializer,
# # #     BugReportAdminUpdateSerializer,
# # #     ResearcherSignupSerializer,
# # #     CompanySignupSerializer
# # # )
# # # from rest_framework.decorators import action
# # # from rest_framework.response import Response
# # # from rest_framework import generics, status


# # # class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
# # #     def validate(self, attrs):
# # #         data = super().validate(attrs)
# # #         data['role'] = self.user.role

# # #         # Researcher login response
# # #         if self.user.role == 'researcher':
# # #             profile = getattr(self.user, 'researcher', None)
# # #             data['profile'] = {
# # #                 'bio': getattr(profile, 'bio', '')
# # #             }

# # #         # Company login response
# # #         elif self.user.role == 'company':
# # #             profile = getattr(self.user, 'company', None)
# # #             data['profile'] = {
# # #                 'company_name': getattr(profile, 'company_name', '')
# # #             }

# # #         return data


# # # class CustomTokenObtainPairView(TokenObtainPairView):
# # #     permission_classes = [AllowAny]
# # #     serializer_class = CustomTokenObtainPairSerializer


# # # class BugReportViewSet(viewsets.ModelViewSet):

# # #     def get_serializer_class(self):
# # #         if self.request.user.role == 'admin':
# # #             return BugReportAdminUpdateSerializer
# # #         return BugReportSerializer

# # #     def get_permissions(self):
# # #         if self.action == 'create':
# # #             return [IsResearcher()]
# # #         elif self.action in ['update', 'partial_update', 'destroy']:
# # #             return [IsAdmin()]
# # #         return [permissions.IsAuthenticated()]

# # #     def get_queryset(self):
# # #         user = self.request.user

# # #         # Researcher sees their submitted bugs
# # #         if user.role == 'researcher':
# # #             try:
# # #                 return BugReport.objects.filter(researcher=user.researcher)
# # #             except:
# # #                 return BugReport.objects.none()

# # #         # Company sees their incoming bug reports
# # #         if user.role == 'company':
# # #             try:
# # #                 return BugReport.objects.filter(company=user.company)
# # #             except:
# # #                 return BugReport.objects.none()

# # #         # Admin sees all
# # #         if user.role == 'admin':
# # #             return BugReport.objects.all()

# # #         return BugReport.objects.none()

# # #     @action(detail=False, methods=['get'], url_path='vulnerability-types')
# # #     def vulnerability_types(self, request):
# # #         types = [v[0] for v in BugReport.VULNERABILITY_TYPES]
# # #         return Response({'vulnerability_types': types})


# # # class ResearcherSignupView(generics.CreateAPIView):
# # #     serializer_class = ResearcherSignupSerializer

# # #     def post(self, request, *args, **kwargs):
# # #         serializer = self.get_serializer(data=request.data)
# # #         serializer.is_valid(raise_exception=True)
# # #         serializer.save()
# # #         return Response(
# # #             {"message": "Researcher account created successfully"},
# # #             status=status.HTTP_201_CREATED
# # #         )


# # # class CompanySignupView(generics.CreateAPIView):
# # #     serializer_class = CompanySignupSerializer

# # #     def post(self, request, *args, **kwargs):
# # #         serializer = self.get_serializer(data=request.data)
# # #         serializer.is_valid(raise_exception=True)
# # #         serializer.save()
# # #         return Response(
# # #             {"message": "Company account created successfully"},
# # #             status=status.HTTP_201_CREATED
# # #         )

# # from rest_framework_simplejwt.views import TokenObtainPairView
# # from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
# # from rest_framework.permissions import AllowAny
# # from rest_framework import viewsets, permissions
# # from .permissions import IsAdmin, IsResearcher
# # from .models import BugReport
# # from .serializers import (
# #     BugReportSerializer,
# #     BugReportAdminUpdateSerializer,
# #     ResearcherSignupSerializer,
# #     CompanySignupSerializer
# # )
# # from rest_framework.decorators import action
# # from rest_framework.response import Response
# # from rest_framework import generics, status


# # class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
# #     def validate(self, attrs):
# #         data = super().validate(attrs)
# #         data['role'] = self.user.role

# #         # Adjust these attribute names based on your User model relationships:
# #         if self.user.role == 'researcher':
# #             profile = getattr(self.user, 'researcher_profile', None)  # <-- check this name
# #             data['profile'] = {
# #                 'bio': getattr(profile, 'bio', '') if profile else ''
# #             }
# #         elif self.user.role == 'company':
# #             profile = getattr(self.user, 'company_profile', None)    # <-- check this name
# #             data['profile'] = {
# #                 'company_name': getattr(profile, 'company_name', '') if profile else ''
# #             }

# #         return data


# # class CustomTokenObtainPairView(TokenObtainPairView):
# #     permission_classes = [AllowAny]
# #     serializer_class = CustomTokenObtainPairSerializer


# # class BugReportViewSet(viewsets.ModelViewSet):

# #     def get_serializer_class(self):
# #         if self.request.user.role == 'admin':
# #             return BugReportAdminUpdateSerializer
# #         return BugReportSerializer

# #     def get_permissions(self):
# #         if self.action == 'create':
# #             return [IsResearcher()]
# #         elif self.action in ['update', 'partial_update', 'destroy']:
# #             return [IsAdmin()]
# #         return [permissions.IsAuthenticated()]

# #     def get_queryset(self):
# #         user = self.request.user

# #         if user.role == 'researcher':
# #             try:
# #                 return BugReport.objects.filter(researcher=user.researcher)
# #             except Exception:
# #                 return BugReport.objects.none()

# #         if user.role == 'company':
# #             try:
# #                 return BugReport.objects.filter(company=user.company
# #                 )
# #             except Exception:
# #                 return BugReport.objects.none()

# #         if user.role == 'admin':
# #             return BugReport.objects.all()

# #         return BugReport.objects.none()

# #     def perform_create(self, serializer):
# #         user = self.request.user

# #         if user.role == 'researcher':
# #             serializer.save(researcher=user.researcher)
# #         elif user.role == 'company':
# #             serializer.save(company=user.company
# #             )
# #         else:
# #             serializer.save()

# #     @action(detail=False, methods=['get'], url_path='vulnerability-types')
# #     def vulnerability_types(self, request):
# #         types = [v[0] for v in BugReport.VULNERABILITY_TYPES]
# #         return Response({'vulnerability_types': types})


# # class ResearcherSignupView(generics.CreateAPIView):
# #     serializer_class = ResearcherSignupSerializer

# #     def post(self, request, *args, **kwargs):
# #         serializer = self.get_serializer(data=request.data)
# #         serializer.is_valid(raise_exception=True)
# #         serializer.save()
# #         return Response(
# #             {"message": "Researcher account created successfully"},
# #             status=status.HTTP_201_CREATED
# #         )


# # class CompanySignupView(generics.CreateAPIView):
# #     serializer_class = CompanySignupSerializer

# #     def post(self, request, *args, **kwargs):
# #         serializer = self.get_serializer(data=request.data)
# #         serializer.is_valid(raise_exception=True)
# #         serializer.save()
# #         return Response(
# #             {"message": "Company account created successfully"},
# #             status=status.HTTP_201_CREATED
# #         )
# from rest_framework_simplejwt.views import TokenObtainPairView
# from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
# from rest_framework.permissions import AllowAny
# from rest_framework import viewsets, permissions, generics, status
# from rest_framework.decorators import action
# from rest_framework.response import Response

# from .permissions import IsAdmin, IsResearcher
# from .models import BugReport
# from .serializers import (
#     BugReportSerializer,
#     BugReportAdminUpdateSerializer,
#     ResearcherSignupSerializer,
#     CompanySignupSerializer
# )


# class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
#     def validate(self, attrs):
#         data = super().validate(attrs)
#         data['role'] = self.user.role

#         if self.user.role == 'researcher':
#             profile = getattr(self.user, 'researcher_profile', None)
#             data['profile'] = {
#                 'bio': getattr(profile, 'bio', '') if profile else ''
#             }
#         elif self.user.role == 'company':
#             profile = getattr(self.user, 'company_profile', None)
#             data['profile'] = {
#                 'company_name': getattr(profile, 'company_name', '') if profile else ''
#             }

#         return data


# class CustomTokenObtainPairView(TokenObtainPairView):
#     permission_classes = [AllowAny]
#     serializer_class = CustomTokenObtainPairSerializer


# class BugReportViewSet(viewsets.ModelViewSet):

#     def get_serializer_class(self):
#         if self.request.user.role == 'admin':
#             return BugReportAdminUpdateSerializer
#         return BugReportSerializer

#     def get_permissions(self):
#         if self.action == 'create':
#             return [IsResearcher()]
#         elif self.action in ['update', 'partial_update', 'destroy']:
#             return [IsAdmin()]
#         return [permissions.IsAuthenticated()]

#     def get_queryset(self):
#         user = self.request.user

#         if user.role == 'researcher':
#             try:
#                 return BugReport.objects.filter(researcher=user.researcher)
#             except Exception:
#                 return BugReport.objects.none()

#         if user.role == 'company':
#             try:
#                 return BugReport.objects.filter(company=user.company)
#             except Exception:
#                 return BugReport.objects.none()

#         if user.role == 'admin':
#             return BugReport.objects.all()

#         return BugReport.objects.none()

#     def perform_create(self, serializer):
#         user = self.request.user

#         if user.role == 'researcher':
#             serializer.save(researcher=user.researcher)
#         elif user.role == 'company':
#             serializer.save(company=user.company)
#         else:
#             serializer.save()

#     @action(detail=False, methods=['get'], url_path='vulnerability-types')
#     def vulnerability_types(self, request):
#         types = [v[0] for v in BugReport.VULNERABILITY_TYPES]
#         return Response({'vulnerability_types': types})


# class ResearcherSignupView(generics.CreateAPIView):
#     permission_classes = [AllowAny]
#     serializer_class = ResearcherSignupSerializer

#     def post(self, request, *args, **kwargs):
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(
#             {"message": "Researcher account created successfully"},
#             status=status.HTTP_201_CREATED
#         )


# class CompanySignupView(generics.CreateAPIView):
#     permission_classes = [AllowAny]
#     serializer_class = CompanySignupSerializer

#     def post(self, request, *args, **kwargs):
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(
#             {"message": "Company account created successfully"},
#             status=status.HTTP_201_CREATED
#         )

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
from ..reports.tasks import send_bug_report_email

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



def submit_bug(request):
    # ... your logic for saving the report
    report_id = 10  # example
    send_bug_report_email.delay(report_id)  # <--- this runs in background
    return HttpResponse("Bug submitted!")
