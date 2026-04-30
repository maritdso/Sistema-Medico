from django.contrib import admin

from intranet import models

@admin.register(models.Medico) # O @ é um decoradores, decorations
class MedicoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome','cpf', 'email', 'telefone', 'especialidade', 'ativo', )
    
@admin.register(models.Paciente)
class PacienteAdmin(admin.ModelAdmin):
    
    list_display = ('id', 'nome','cpf', 'email', 'telefone', 'ativo', )
    
@admin.register(models.Secretaria)
class SecretariaAdmin(admin.ModelAdmin):
    list_display = ('id','nome','cpf', 'email', 'telefone', 'ativo' ,'NumeroCarteiraDeTrabalho',)
    
@admin.register(models.Consulta)
class Consulta(admin.ModelAdmin):
    list_display = ('id', 'paciente_id','medico_id', 'status', )
    
    #Usuario: foot
    #senha 123456789
    

# Register your models here.

