from django.contrib import admin
from django.urls import path
from playlist.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('favourite/',favourite,name='favourite'),
    path('Liked_Songs/',Liked_Songs,name='Liked_Songs'),
]
