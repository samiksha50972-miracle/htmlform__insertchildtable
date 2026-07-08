
from django.contrib import admin
from django.urls import path
from app.views import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path('insertTopic/',insertintotopic,name='insertintotopic'),
    path('insertintowebpage/',insertintowebpage,name='insertintowebpage'),
    path('select_multiple/',select_multiple,name='select_multiple'),
    path('selectwebpage/',selectwebpage,name='selectwebpage'),
    path('insertintoaccess/',insertintoaccess,name='insertintoaccess'),
]
