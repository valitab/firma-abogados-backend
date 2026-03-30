from django.contrib import admin
from .models import Cliente, Abogado, Caso, Documento

admin.site.register(Cliente)
admin.site.register(Abogado)
class CasoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'estado', 'cliente', 'abogado')
    list_filter = ('estado',)

admin.site.register(Caso, CasoAdmin)