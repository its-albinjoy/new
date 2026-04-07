from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from rest_framework.response import Response
from.models import student
from.new1 import newone
from rest_framework.decorators import api_view
@api_view(['GET','POST'])
def display(request):
    if request.method=='GET':
        data=student.objects.all()
        s=newone(data,many=True)
        return Response(s.data)
    elif request.method=='POST':
        m=newone(data=request.data)
        if m.is_valid():
            m.save()
            return Response(m.data)
        else:
            return Response(m.errors)
@api_view(['GET','PUT','DELETE'])     
def search(request,id):

    try:
        a=student.objects.get(id=id)
    except Exception as e:
        return HttpResponse (e)

    if request.method == 'GET':
        s=newone(a)
        return Response(s.data)
    elif request.method=='PUT':
        m=newone(a,data=request.data)
        if m.is_valid():
            m.save()
            return Response(m.data)
        else:
            return Response(m.errors)
    elif request.method=='DELETE':
        a.delete()
        return HttpResponse("removed")





    



