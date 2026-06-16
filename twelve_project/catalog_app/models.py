from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

MAX_LENGHT = 255

# class Category(models.Model):
#     name = models.CharField(max_length=MAX_LENGHT, verbose_name='Наименование')
#     description = models.TextField(null=True, blank=True, verbose_name='Описание')

#     def __str__(self):
#         return self.name
    
#     class Meta:
#         verbose_name = 'Категория'
#         verbose_name_plural = 'Категории'

# class Collection(models.Model):
#     name = models.CharField(max_length=MAX_LENGHT, verbose_name='Наименование')
#     description = models.TextField(null=True, blank=True, verbose_name='Описание')

#     def __str__(self):
#         return self.name
    
#     class Meta:
#         verbose_name = 'Коллекция'
#         verbose_name_plural = 'Коллекции'

# class Tree(models.Model):
#     name = models.CharField(max_length=MAX_LENGHT, verbose_name='Наименование')
#     description = models.TextField(null=True, blank=True, verbose_name='Описание')
#     price = models.FloatField(verbose_name='Цена')
#     size = models.PositiveIntegerField(default=44, verbose_name='Размер')
#     color = models.CharField(max_length=MAX_LENGHT, verbose_name='Цвет')
#     photo = models.ImageField(upload_to='image/%Y/%m/%d', null=True, blank=True, verbose_name='Изображение')
#     create_date = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления заказа')
#     is_exists = models.BooleanField(default=True, verbose_name='Доступность заказов')

#     category = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name='Категория')
#     collection = models.ManyToManyField(Collection, verbose_name='Коллекция')

#     def __str__(self): 
#         return f"{self.name} ({self.price} руб.)"
    
#     class Meta:
#         verbose_name = 'Одежда'
#         verbose_name_plural = 'Одежды'

class Category(models.Model):
    name = models.CharField(max_length=MAX_LENGHT, verbose_name='Наименование')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')
    photo = models.ImageField(upload_to='image/%Y/%m/%d', null=True, blank=True, verbose_name='Изображение')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

class Product(models.Model):
    unit_choices = [('шт', 'Штуки'), ('m3', 'Кубометры'), ('m2', 'Квадратные метры'), ('п.м', 'Погонные метры')]

    name = models.CharField(max_length=MAX_LENGHT, verbose_name='Наименование')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')
    unit = models.CharField(max_length=MAX_LENGHT, choices=unit_choices, default='шт', verbose_name='Единица измерения')
    is_active = models.BooleanField(default=True, verbose_name='Доступность товаров')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name='Категория')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'

class LumberStandartSize(models.Model):
    width = models.PositiveIntegerField(default=0, verbose_name="Ширина (мм)")
    thickness = models.PositiveIntegerField(verbose_name='Толщина (мм)')
    name_repr = models.CharField(max_length=MAX_LENGHT, verbose_name='Представление')
    is_beam = models.BooleanField(default=False, verbose_name='Является брусом')

    def __str__(self):
        return self.name_repr
    
    class Meta:
        verbose_name = 'Стандартный размер'
        verbose_name_plural = 'Стандартные размеры'

class GradeDefinition(models.Model):
    grade_name = models.CharField(max_length=MAX_LENGHT, verbose_name='Наименование сорта')
    description = models.TextField(verbose_name='Описание сорта')
    price_coefficient = models.DecimalField(max_digits=5, decimal_places=2, default=1.0, validators=[MinValueValidator(0)], verbose_name='Коэффициент цены')
    photo_example = models.ImageField(upload_to='image/%Y/%m/%d', null=True, blank=True, verbose_name='Фото примера')

    def __str__(self):
        return self.grade_name
    
    class Meta:
        verbose_name = 'Сорт'
        verbose_name_plural = 'Сорта'

class AdditionalService(models.Model):
    price_type_choices = [('fixed', 'Фиксированная цена'), ('coefficient', 'Коэффициент к цене товара')]
    unit_choices = [('per_m3', 'за кубометр'), ('per_item', 'за штуку'), ('per_order', 'за заказ')]
    
    name = models.CharField(max_length=MAX_LENGHT, verbose_name='Наименование')
    price_type = models.CharField(max_length=MAX_LENGHT, choices=price_type_choices, default='fixed', verbose_name='Тип ценообразования услуги')
    price_value = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    unit = models.CharField(max_length=MAX_LENGHT, choices=unit_choices, default='per_order', verbose_name='Единица товара')
    is_active = models.BooleanField(default=True, verbose_name='Активность услуги')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'

class Provider(models.Model):
    name = models.CharField(max_length=MAX_LENGHT, verbose_name='Наименование')
    contact_person = models.CharField(max_length=MAX_LENGHT, verbose_name='Контактное лицо')
    phone = models.CharField(max_length=MAX_LENGHT, verbose_name='Телефон')
    email = models.EmailField(verbose_name='Email')
    address = models.CharField(max_length=MAX_LENGHT, verbose_name='Адрес')
    inn = models.CharField(max_length=MAX_LENGHT, unique=True, verbose_name='ИНН')
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0, validators=[MinValueValidator(0), MaxValueValidator(5)], verbose_name='Рейтинг')
    photo_logo = models.ImageField(upload_to='image/%Y/%m/%d', null=True, blank=True, verbose_name='Логотип')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Поставщик'
        verbose_name_plural = 'Поставщики'

class ProductBatch(models.Model):
    lenght = models.PositiveIntegerField(verbose_name='Длина (мм)')
    quantity = models.PositiveIntegerField(default=0, verbose_name='Количество (шт)')
    price_per_unit = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Цена за единицу')
    arrival_date = models.DateField(auto_now_add=True, verbose_name='Дата поступления')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name='Товар')
    provider = models.ForeignKey(Provider, on_delete=models.PROTECT, verbose_name='Поставщик')
    size = models.ForeignKey(LumberStandartSize, on_delete=models.PROTECT, verbose_name='Размер')
    grade = models.ForeignKey(GradeDefinition, on_delete=models.PROTECT, verbose_name='Сорт')

    def __str__(self):
        return f"{self.product.name} - {self.size} ({self.lenght}мм) - {self.quantity}шт"
    
    class Meta:
        verbose_name = 'Партия товара'
        verbose_name_plural = 'Партии товара'

class CustomerOrder(models.Model):
    status_choices = [('new', 'Новый'), ("confirmed", 'Подтвержден'), ('processing', 'В обработке'), ('paid', 'Оплачен'), ('shipped', 'Отгружен'), ('delivered', 'Доставлен'), ('cancelled', 'Отменен')]
    
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=MAX_LENGHT, choices=status_choices, default='new', verbose_name='Статус')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='Итоговая сумма')
    delivery_address = models.CharField(max_length=MAX_LENGHT, verbose_name='Адрес доставки')
    comment = models.TextField(null=True, blank=True, verbose_name='Комментарий,')
    
    user = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name='Покупатель', null=True, blank=True)
    product_batches = models.ManyToManyField(ProductBatch, through='AdditionalInformation', verbose_name='Партии товара')

    def __str__(self):
        return f"Заказ №{self.id} - {self.user.username} ({self.order_date.strftime('%d.%m.%Y')})"
    
    class Meta:
        verbose_name = 'Заказ клиента'
        verbose_name_plural = 'Заказы клиента'

class AdditionalInformation(models.Model):
    customer_order = models.ForeignKey(CustomerOrder, on_delete=models.PROTECT, verbose_name='Заказ')
    product_batch = models.ForeignKey(ProductBatch, on_delete=models.PROTECT, verbose_name='Партия товара')
    quantity = models.PositiveIntegerField(verbose_name='Количество')
    price_fixed = models.DecimalField(max_digits=10, decimal_places=1, verbose_name='Фиксированная цена')
    services = models.ManyToManyField(AdditionalService, blank=True, verbose_name='Услуги')
    
    def __str__(self):
        return f"{self.customer_order} - {self.price_fixed} - {self.quantity}шт"
    
    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказа'

class Order(models.Model):
    SHOP = "SH"
    COURIER = 'CR'
    PICKUPPOINT = 'PP'
    TYPE_DELIVERY = [
        (SHOP, 'Вывоз и магазина'),
        (COURIER, 'Курьер'),
        (PICKUPPOINT, 'Пункт выдачи заказов')
    ]

    user = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name='Пользователь', related_name='orders', null=True, blank=True)
    buyer_firstname = models.CharField(max_length=MAX_LENGHT, verbose_name='Фамилия покупателя')
    buyer_name = models.CharField(max_length=MAX_LENGHT, verbose_name='Имя покупателя')
    buyer_surname = models.CharField(max_length=MAX_LENGHT, blank=True, null=True, verbose_name='Отчество покупателя')
    comment = models.CharField(max_length=MAX_LENGHT, blank=True, null=True, verbose_name='Комментарий к заказу')
    delivery_address = models.CharField(max_length=MAX_LENGHT, verbose_name='Адрес доставки')
    delivery_type = models.CharField(max_length=2, choices=TYPE_DELIVERY, default=SHOP, verbose_name='Способ доставки')
    price = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name='Сумма заказа')
    date_create = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания заказа')
    date_finish = models.DateTimeField(blank=True, null=True, verbose_name='Дата завершения заказа')
    product_batches = models.ManyToManyField('ProductBatch', through='Pos_order', verbose_name='Партии товара')
    
    def str(self):
        return f'#{self.pk} - {self.buyer_firstname} {self.buyer_name} ({self.date_create})'
    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

class Pos_order(models.Model):
    product_batch = models.ForeignKey(ProductBatch, on_delete=models.PROTECT, verbose_name='Партия товара')
    order = models.ForeignKey(Order, on_delete=models.PROTECT, verbose_name='Заказ')
    count = models.PositiveIntegerField(default=1, verbose_name='Количество')
    discount = models.PositiveIntegerField(default=0, verbose_name='Скидка на позицию')

    def str(self):
        return (
            f'{self.order.pk} {self.product_batch.product.name} '
            f'({self.order.buyer_firstname} {self.order.buyer_name})'
        )
    
    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказов'