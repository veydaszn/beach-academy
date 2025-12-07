from django.contrib import admin
from django.urls import path, include
from accounts.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('accounts.urls')),
    path('', home, name='home'),
    # path('api/students/', include('apps.students.urls')), etc.
]
