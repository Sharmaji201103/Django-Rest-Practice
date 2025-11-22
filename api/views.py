from django.shortcuts import render,get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Games
from .serlializers import GamesSerializer
from rest_framework import serializers
from rest_framework import status

@api_view(['GET'])
def ApiOverview(request):
    api_urls={
        'all_items':'/',
        'Search by Category':'/?category=category_name',
        'Search by Subcategory':'/?subcategory=category_name',
        'Add':'/create',
        'Update':'/update/pk',
        'Delete':'/item/pk/delete'
    }
    return Response(api_urls)

@api_view(['POST'])
def add_items(request):
    item=GamesSerializer(data=request.data)
    
    if Games.objects.filter(**request.data).exists():
        raise serializers.ValidationError('This tem already exists')
    
    if item.is_valid():
        item.save()
        return Response(item.data)
    else:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
@api_view(['GET'])
def view_items(request):
    if request.query_params:
        items=Games.objects.filter(**request.query_params.dict())
    else:
        items=Games.objects.all()
        
    if items:
        serializer=GamesSerializer(items,many=True)
        return Response(serializer.data)
    else:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
@api_view(['POST'])
def update_items(request,pk):
    items=Games.objects.get(pk=pk)
    data=GamesSerializer(instance=items,data=request.data)
    
    if data.is_valid():
        data.save()
        return Response(data.data)
    
@api_view(['DELETE'])
def delete_item(request,pk):
    items=get_object_or_404(Games,pk=pk)
    items.delete()
    return Response(status=status.HTTP_202_ACCEPTED)