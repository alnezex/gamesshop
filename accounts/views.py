from django.shortcuts import render
from accounts.forms import SignupForm
from django.urls import reverse_lazy # perenapravlenie kuda nado
from django.views.generic import CreateView



class UserSignupView(CreateView):
    form_class = SignupForm
    success_url = reverse_lazy('login')
    template_name = 'accounts/signup.html' 



# Create your views here.
#model view template - View
# аутентификация - вход в свой аккаунт
#авторизация - выдача прав при входе в свой аккаунт
# 
#view - Обработка запросов


