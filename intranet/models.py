from  django.utils import timezone

from django.db import models

#criar modelo do médico com seus atributos

class Medico(models.Model):                             #cria a classe médico que herda de models.Model (Tabela do banco de dados chamada Medico)
                                                        #Atributos = caracteristicas = variaveis 
    nome = models.CharField(max_length=50)              # cria o campo nome do tipo CharField () -- Character -- com um limite de 50 caracteres
    sobrenome = models.CharField(max_length=30) 
    cpf = models.CharField(max_length=14, unique=True)  # cria o campo cpf do tipo CharField com um limite de 11 caracteres e valor único
    email = models.EmailField()                         # cria o campo email do tipo EmailField -- validador pra ver se é um email valido -- com valor único
    criacao_data = models.DateTimeField(default=timezone.now)
    telefone = models.CharField(max_length=15)          
    crm = models.CharField(max_length=6)                
    especialidade = models.CharField(max_length=50)
    ativo = models.BooleanField(default=True)
    mensagem = models.TextField(blank=True)
    imagem = models.ImageField(upload_to='img/%Y/%m/', blank=True)
          
    # Metodos = ações  =  Funções
    def __str__(self):
        return f'{self.nome} {self.sobrenome}'
    
class Paciente(models.Model):
    
    nome = models.CharField(max_length=50)              # cria o campo nome do tipo CharField () -- Character -- com um limite de 50 caracteres
    sobrenome = models.CharField(max_length=30) 
    cpf = models.CharField(max_length=13, unique=True)  # cria o campo cpf do tipo CharField com um limite de 11 caracteres e valor único
    email = models.EmailField()                         # cria o campo email do tipo EmailField -- validador pra ver se é um email valido -- com valor único
    criacao_data = models.DateTimeField(default=timezone.now)
    telefone = models.CharField(max_length=15)          
    # crm = models.CharField(max_length=6)                
    # especialidade = models.CharField(max_length=50)
    ativo = models.BooleanField(default=True)
    mensagem = models.TextField(blank=True)
    imagem = models.ImageField(upload_to='img/%Y/%m/', blank=True)
    
    # Metodos = ações  =  Funções
    def __str__(self):
        return f'{self.nome} {self.sobrenome}'
    
    
    
class Secretaria(models.Model):
    
    nome = models.CharField(max_length=50) 
    cpf = models.CharField(max_length=11, unique=True)  
    email = models.EmailField()
    telefone = models.CharField(max_length=15)
    ativo = models.BooleanField(default=True)
    NumeroCarteiraDeTrabalho = models.CharField(max_length=20)

class Consulta (models.Model):
    paciente_id = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    medico_id = models.ForeignKey(Medico, on_delete=models.CASCADE)
    horario = models.DateTimeField(default=timezone.now)
    observacao = models.TextField(blank=True)
    status = models.CharField(
        default='A',
        max_length=1,
        choices=(
            ('A', 'Agendado'),
            ('R', 'Realizado'),
            ('M', 'Confirmado'),
            ('C', 'cancelado'),
            
            
        )
    )
    
    def __str__(self):
        return f'Consulta{self.status} com sucesso. '