from rest_framework import viewsets
from .models import Cliente, Abogado, Caso
from .serializers import ClienteSerializer, AbogadoSerializer, CasoSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Caso

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class AbogadoViewSet(viewsets.ModelViewSet):
    queryset = Abogado.objects.all()
    serializer_class = AbogadoSerializer


class CasoViewSet(viewsets.ModelViewSet):
    queryset = Caso.objects.all()
    serializer_class = CasoSerializer

@api_view(['GET'])
def casos_abiertos(request):
    casos = Caso.objects.filter(estado='abierto')
    data = [{"titulo": c.titulo, "cliente": c.cliente.nombre} for c in casos]
    return Response(data)

@api_view(['GET'])
def casos_por_cliente(request, cliente_id):
    casos = Caso.objects.filter(cliente_id=cliente_id)
    serializer = CasoSerializer(casos, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def casos_por_abogado(request, abogado_id):
    casos = Caso.objects.filter(abogado_id=abogado_id)
    data = [{"titulo": c.titulo} for c in casos]
    return Response(data)

@api_view(['GET'])
def resumen_sistema(request):
    data = {
        "clientes": Cliente.objects.count(),
        "abogados": Abogado.objects.count(),
        "casos": Caso.objects.count(),
    }
    return Response(data)