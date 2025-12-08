from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include([
        path('accounts/', include('accounts.urls')),
        path('students/', include('students.urls')),
        path('teachers/', include('teachers.urls')),
        path('parents/', include('parents.urls')),
        path('classes/', include('classes.urls')),
        path('attendance/', include('attendance.urls')),
        path('grades/', include('grades.urls')),
        path('fees/', include('fees.urls')),
        path('timetable/', include('timetable.urls')),
        path('messaging/', include('messaging.urls')),
        path('announcements/', include('announcements.urls')),
        path('dashboard/', include('dashboard.urls')),
    ])),
    path('', home, name='home'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
