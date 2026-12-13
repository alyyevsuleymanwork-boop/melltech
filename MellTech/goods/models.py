from django.db import models

# Create your models here.
class Categories(models.Model):
    name = models.CharField(max_length=50, verbose_name='Название')
    slug = models.SlugField(max_length=100, unique=True, blank=True, null=True, verbose_name='URL')
    image = models.ImageField(upload_to='goods/images', verbose_name='Фото', null=True, blank= True)

    class Meta:
        db_table = 'category'
        verbose_name = 'Категорию'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name

class Products(models.Model):
    name = models.CharField(max_length=50, verbose_name='Название')
    slug = models.SlugField(max_length=100, unique=True, null=True, blank=True, verbose_name='URL')
    price = models.DecimalField(default=0.00, max_digits=7, decimal_places=2, verbose_name='Цена')
    discount = models.DecimalField(default=0.00, max_digits=7, decimal_places=2, verbose_name='Скидка')
    description = models.TextField(max_length=400, blank=True, null=True, verbose_name='Описание')
    is_available = models.BooleanField(default=True, verbose_name='Есть или нет')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    image = models.ImageField(upload_to='goods/images', verbose_name='Фото', null=True, blank=True)
    category = models.ForeignKey(to=Categories, on_delete=models.CASCADE, verbose_name='Привязанность к категории')

    class Meta:
        db_table = 'product'
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        ordering = ('id' ,)

    def __str__(self):
        return self.name

    def sell_price(self):
        if self.discount:
            return round(self.price - self.price * self.discount / 100)
        return self.price