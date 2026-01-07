# from django.urls import path
# from .views import ResearcherSignupView, CompanySignupView, CustomTokenObtainPairView


# urlpatterns = [
#     path('auth/signup/researcher/', ResearcherSignupView.as_view(), name='researcher-signup'),
#     path('auth/signup/company/', CompanySignupView.as_view(), name='company-signup'),
#     path('auth/login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
#     path('signup/researcher/', ResearcherSignupView.as_view(), name='researcher-signup'),
#     path('signup/company/', CompanySignupView.as_view(), name='company-signup'),
#     path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),

# ]

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BugReportViewSet, ResearcherSignupView, CompanySignupView, CustomTokenObtainPairView


urlpatterns = [
    # Your existing auth/signup/login URLs
    path('auth/signup/researcher/', ResearcherSignupView.as_view(), name='researcher-signup'),
    path('auth/signup/company/', CompanySignupView.as_view(), name='company-signup'),
    path('auth/login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),

    # Alternative signup/login without "auth/" prefix if you want
    path('signup/researcher/', ResearcherSignupView.as_view(), name='researcher-signup'),
    path('signup/company/', CompanySignupView.as_view(), name='company-signup'),
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),

]
