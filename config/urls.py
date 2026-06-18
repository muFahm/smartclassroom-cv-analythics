from django.contrib import admin
from django.urls import path
from smartclassroom import views as sc_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/inferensi/', sc_views.receive_inference, name='receive_inference'),
    path('api/logs/', sc_views.logs_api, name='logs_api'),
    path('', sc_views.dashboard_view, name='dashboard'),
    path('recognition/', sc_views.recognition_view, name='recognition'),
    path('emotion/', sc_views.emotion_view, name='emotion'),
    path('result/', sc_views.result_view, name='result'),
]