from rest_framework import serializers
from .models import Cliente, Abogado, Caso, Documento

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'


class AbogadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Abogado
        fields = '__all__'


class CasoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Caso
        fields = '__all__'


class DocumentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Documento
        fields = '__all__'