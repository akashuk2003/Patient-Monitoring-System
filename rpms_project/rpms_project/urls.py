from django.contrib import admin
from django.urls import path, include
from monitoring.views import dashboard, add_vitals, view_patient_detail
from accounts.views import signup_view
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', dashboard, name='dashboard'),
    path('add/', add_vitals, name='add_vitals'),
    path('patient/<int:pk>/', view_patient_detail, name='view_patient_detail'),
    path('accounts/signup/', signup_view, name='signup'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),]