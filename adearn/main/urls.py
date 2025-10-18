from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # path('', views.home_page, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('music/', views.music_view, name="music"),
    path('profile/', views.profile, name='profile'),
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('listen/', views.listen_music, name='listen_music'),
    path('upload/', views.upload_music, name='upload_song'),
    path('listener/', views.listener_dashboard, name='listener'),
    path('analytics/', views.analytics_view, name='analytics'),
    path('user/delete/<int:pk>/', views.delete_user, name='delete_user'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
