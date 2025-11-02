# from django.shortcuts import render
# from django.http import HttpResponse
#
# def results_view(request):
#     subjects = {'s1':'Python','s2':'Django','s3':'Rest_API','s4':'Numpy','s5':'Pandas', 's6':'Matplotlib'}
#     return render(request,'results.html',subjects)
from http.client import HTTPResponse

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

def demo(request):
    return HttpResponse('hello world')

def results(request):
    subjects = {'sub1': 'Python', 'sub2': 'Django', 'sub3': 'HTML'}
    return render(request, 'results.html', subjects)