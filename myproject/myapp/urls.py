from django.urls import path
from django.contrib import admin
from . import views
urlpatterns = [
               # path('admin/',admin.site.urls),
               # # path('',views.home),
               # path('hello/',views.say_hello),
               # path('time/',views.show_time),
               # path('json/',views.get_data),
               # path('data/',views.student_count),
               path("",views.home,name="home"),
               
    
]
