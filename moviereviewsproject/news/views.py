from django.shortcuts import render
from . models import News
# Create your views here.

def news(request):
    news=News.objects.all().order_by('-data')
    return render(request,'news.html',{'news':news})