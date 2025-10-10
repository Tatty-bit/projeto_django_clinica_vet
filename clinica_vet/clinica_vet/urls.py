
from django.contrib import admin
from django.urls import path
from App_vet.views import cadastrar_tutor
from App_vet.views import cadastrar_animal
from App_vet.views import home




urlpatterns = [
    path('admin/', admin.site.urls),
    path('cadastrar_tutor/', cadastrar_tutor, name='cadastrar_tutor'),
    path("cadastrar_animal/",cadastrar_animal, name="Cadastrar_animal"),
    path("", home, name="inicio"),
]
