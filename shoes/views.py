from django.http import HttpResponse
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product
from .serializers import ProductSerializer
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAdminUser
from rest_framework.permissions import IsAuthenticated , IsAuthenticatedOrReadOnly
from .permissions import IsEditor 


from rest_framework.viewsets import ModelViewSet
class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes =[IsAuthenticatedOrReadOnly]
    

"""
@api_view(['GET'])
@permission_classes([IsAuthenticatedOrReadOnly])
def get_products(request):
    
    products = Product.objects.all()
    
    serializer = ProductSerializer(products,many=True, context={'request':request})
    return Response(serializer.data)



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_product(request):
    serializer = ProductSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    
    return Response(serializer.errors, status=400)

@api_view(['PUT'])
@permission_classes([IsEditor])
def update_products(request,id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status=404)
    serializer = ProductSerializer(product,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=201)
    
    return Response(serializer.errors,status=400)



@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def delete_product(request, id):
    product = Product.objects.get(id=id)
    product.delete()
    return Response(status=204)   
"""

