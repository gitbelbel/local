from django.urls import path
from . import views

# 
from rest_framework import routers

router = routers.DefaultRouter()
router.register('instanceRest', views.InstanceViewSet)


urlpatterns = [
    path('instance/', views.instance, name='instance'),
    path('addInstance/', views.addInstance, name='addInstance'),
    path('modInstance/<str:pk>', views.modInstance, name='modInstance'),
    path('detInstance/<str:pk>', views.detInstance, name='detInstance'),
    path('supInstance/<str:pk>', views.supInstance, name='supInstance'),
    path('rectif/', views.rectif, name='rectif'),
    path('addRectif/', views.addRectif, name='addRectif'),
    path('supRectif/<str:pk>', views.supRectif, name='supRectif'),
    path('modRectif/<str:pk>', views.modRectif, name='modRectif'),
]