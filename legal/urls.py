from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClienteViewSet, AbogadoViewSet, CasoViewSet, casos_por_cliente

router = DefaultRouter()
router.register(r'clientes', ClienteViewSet)
router.register(r'abogados', AbogadoViewSet)
router.register(r'casos', CasoViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('casos/cliente/<int:cliente_id>/', casos_por_cliente),
]