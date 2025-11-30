from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('/home', admin.site.urls),
    path('', include('prediction.urls')),   # <- this line is mandatory

]
