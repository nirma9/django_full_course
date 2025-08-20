from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# def home(request):
#                return HttpResponse("""<h1>Welcome to Exercise 1 in Django!</h1>
#                                    <p> Click below to watch my full DjNGO playlist!</p>
#                                    <a href=https://www.youtube.com/playlist?list=PL4voVSRnOXkO42E1Tk2yoeTlapO6iPq3b target="_blank">
#                                    Watch Django project </a>""")

#day 7 

# def say_hello(request):
#                return HttpResponse("hello,Django World!.")

# import datetime
# def show_time(request):
#         now=datetime.datetime.now()
#         return HttpResponse(f"time is {now}")

# from models import student
# def student_count(request):
#         count=student.objects.count()
#         return HttpResponse(f"Total studenrs:{count}")

# from django.http import JsonResponse
# def get_data(request):
#         return JsonResponse({'name':'alice','role':'Developer'})



#day 8
# def home(request):
#                #context data ko send to template
#                context ={'title':'TextUtils-home',
#                          'description':'WWelcome to textutils!here you can analyze and modify your text easily.'}
#                return render(request,'home.html',context)


# day 9
def home(request):
               return render(request,'home.html',{'name':'amit'}) 
