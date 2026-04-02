from django.urls import path
from . import views


from rest_framework.routers import DefaultRouter
from .views import ProductViewSet

router = DefaultRouter()
router.register('products' , ProductViewSet)

urlpatterns = router.urls


"""
urlpatterns = [
    path('products/',views.get_products),
    path('products/create/',views.create_product),
    path('products/<int:id>/update/',views.update_products),
    path('products/<int:id>/delete/',views.delete_product),
     
   
]
"""
