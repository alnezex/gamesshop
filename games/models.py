from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse



class Game(models.Model):
    title = models.CharField(max_length=100)
    desc = models.TextField()
    owner = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)   # связь между таблицами
    slug = models.SlugField(unique=True)  #создание уникальной ссылки
    price = models.DecimalField(max_digits=6,decimal_places=2)   #Поле для точных значений
    date_created = models.DateTimeField(auto_now_add=True)   # Сохранить время создания
    date_updated = models.DateTimeField(auto_now=True) # время сохранения
    img = models.ImageField(blank=True)
    # pillow - библиотека которые проверяет изобрежение на вред. код
    
    
    def __str__(self):
        return self.title
    def get_abs_url(self):
        return reverse('game_detail', args=[self.slug])
    

