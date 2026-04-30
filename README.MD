### Comandos do Django

1. Criando um ambiente virtual -> python -m venv venv
2. Ativando ambiente virtual -> .venv\Scripts\activate
3. Instalando Django -> pip install django
4. Criando o projeto djnago -> django-admnin startproject nome_do_projeto .
5. Subindo o servidor -> python manage.py runserver
6. Criando um novo app -> python manage.py startapp nome_projeto
7. Criando um superusuario -> python manage.py createsuperuser
8. Alterando a senha, caso você esqueça -> python manage.py changepassword nome_usuario
9. Gerando o pacote de migração -> python manage.py makemigrations
10. Rodando as alerações do pacote de migração -> python manage.py migrate

## OBSERVAÇÕES:

1. Em python, so podemos ter mais de una classe por arquivo.

## Tipos de dados do framework do ORM

`Charfield()` -> é um campo de texto
    -max_length -> é o tamanho maximo do campo.
    -choices -> é a possibilidade definida para aquele campo.
`EmailField()` -> é um campo de email, ele valida se o email é valido
`DateTimeField()` -> é o campo de data e hora.
    -default -> é o valor padrão.
    -timezone.now -> é a data e hora atual (Local)
`BooleanField()` -> é um campo booleano.
    -default=Trie -> é por padrão verdadeiro.
`TextField()` -> é um campo de texto.
    -Blank=True -> Permite que o campo seja vazio.
`ImageField()` - é um campo de imagem.
    -upload_to - é caminho onde a imagem será salva.
    -%Y é o ano.
    -%M é o Mês.
    -%d é o dia.
`ForeignKey()` -> é um campo de chave estrangeira
    -on_delete=models.CASCADE -> Significa que quando um paciente/medico for deletado, a consulta tambem será deletada.
    -verbose_name -> é o nome do campo que será exibido no admin.

    