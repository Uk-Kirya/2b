import os
from pathlib import Path
from uuid import uuid4

from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField
from django.utils.text import slugify
from mysite.validators import validate_svg


def path_to_variable_images(instance, filename):
    filename = f"{uuid4()}.webp"
    return os.path.join('variables', filename)

def path_to_variable_icons(instance, filename):
    filename = f"{uuid4()}.webp"
    return os.path.join('variables', filename)

def path_to_client_logos(instance, filename):
    filename = f"{uuid4()}.webp"
    return os.path.join('clients', filename)

def path_to_article_images(instance, filename):
    filename = f"{uuid4()}.webp"
    return os.path.join('articles', filename)


class Page(models.Model):
    class Meta:
        verbose_name = 'Страница'
        verbose_name_plural = 'Страницы'
        ordering = 'order',

    TYPE = [
        ('text', 'Текстовая'),
        ('service', 'Услуга'),
        ('contacts', 'Контакты'),
        ('clients', 'Наши клиенты'),
        ('blog', 'Блог'),
    ]

    title = models.CharField(max_length=500, blank=False, verbose_name='Заголовок')
    type = models.CharField(max_length=100, default='text', choices=TYPE, verbose_name='Шаблон')

    subtitle = models.TextField(blank=True, verbose_name='Подзаголовок')
    text = RichTextUploadingField(blank=True, verbose_name='Текст')

    keywords = models.TextField(blank=True, verbose_name='Keywords')
    description = models.TextField(blank=True, verbose_name='Description')

    order = models.IntegerField(default=0, blank=True, verbose_name='Порядок')
    slug = models.SlugField(max_length=500, blank=True, verbose_name='Slug')

    is_active = models.BooleanField(default=True, verbose_name='Активная?')

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)


class Variable(models.Model):
    class Meta:
        verbose_name = 'Переменная'
        verbose_name_plural = 'Переменные'
        ordering = 'order',

    title = models.CharField(max_length=255, blank=True, verbose_name='Заголовок')
    image = models.ImageField(upload_to=path_to_variable_images, blank=True, verbose_name='Картинка')
    icon = models.FileField(upload_to=path_to_variable_icons, blank=True, validators=[validate_svg], verbose_name='Иконка SVG')
    text = models.TextField(blank=True, verbose_name='Текст')
    name = models.CharField(max_length=255, blank=False, verbose_name='name')
    order = models.IntegerField(default=0, blank=False, verbose_name='Порядковый номер')

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if self.pk:
            current_variable = Variable.objects.get(pk=self.pk)

            if self.image:
                try:
                    if current_variable.image and current_variable.image != self.image:
                        current_variable_path_image = Path(current_variable.image.path)
                        if current_variable_path_image.exists():
                            current_variable_path_image.unlink()
                except Variable.DoesNotExist:
                    pass

            if self.icon:
                try:
                    if current_variable.icon and current_variable.icon != self.icon:
                        current_variable_path_icon = Path(current_variable.icon.path)
                        if current_variable_path_icon.exists():
                            current_variable_path_icon.unlink()
                except Variable.DoesNotExist:
                    pass

        super().save(*args, **kwargs)


class Card(models.Model):
    class Meta:
        verbose_name = 'Карточка'
        verbose_name_plural = 'Карточки'
        ordering = 'order',

    title = models.CharField(max_length=500, blank=False, verbose_name='Заголовок')
    icon_svg = models.TextField(blank=False, verbose_name='SVG иконка')
    tag = models.CharField(max_length=255, blank=True, verbose_name='Тег')
    description = models.TextField(blank=True, verbose_name='Описание')
    more = models.CharField(max_length=255, blank=True, verbose_name='Ссылка')
    has_button = models.BooleanField(default=True, verbose_name='Есть кнопка «Подключить»?')
    order = models.IntegerField(default=0, blank=False, verbose_name='Порядковый номер')

    def __str__(self):
        return self.title


class Benefit(models.Model):
    class Meta:
        verbose_name = 'Преимущество'
        verbose_name_plural = 'Преимущества'
        ordering = 'order',

    title = models.CharField(max_length=500, blank=False, verbose_name='Заголовок')
    icon_svg = models.TextField(blank=False, verbose_name='SVG иконка')
    tag = models.CharField(max_length=255, blank=True, verbose_name='Тег')
    description = models.TextField(blank=True, verbose_name='Описание')
    order = models.IntegerField(default=0, blank=False, verbose_name='Порядковый номер')

    def __str__(self):
        return self.title


class Client(models.Model):
    class Meta:
        verbose_name = 'Клиент'
        verbose_name_plural = 'Клиенты'
        ordering = 'order',

    title = models.CharField(max_length=500, blank=False, verbose_name='Заголовок')
    image = models.ImageField(upload_to=path_to_client_logos, blank=True, verbose_name='Логотип')
    image_alt = models.CharField(max_length=255, blank=True, verbose_name='Alt')
    fill = models.BooleanField(default=False, verbose_name='Оранжевая заливка?')
    order = models.IntegerField(default=0, blank=False, verbose_name='Порядковый номер')

    def __str__(self):
        return self.title


class Questions(models.Model):
    class Meta:
        verbose_name = 'Вопрос-ответ'
        verbose_name_plural = 'Вопросы-ответы'
        ordering = 'order',

    question = models.CharField(max_length=500, blank=False, verbose_name='Вопрос')
    answer = models.TextField(blank=False, verbose_name='Ответ')
    order = models.IntegerField(default=0, blank=False, verbose_name='Порядковый номер')

    def __str__(self):
        return self.question


class Article(models.Model):
    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = 'order',

    title = models.CharField(max_length=500, blank=False, verbose_name='Заголовок')
    subtitle = models.TextField(blank=True, verbose_name='Подзаголовок')
    minutes = models.IntegerField(default=1, blank=True, verbose_name='Минут чтения')
    date = models.DateField(auto_now=False, blank=False, verbose_name='Дата публикации')
    image = models.ImageField(upload_to=path_to_article_images, blank=True, verbose_name='Картинка')
    text = RichTextUploadingField(blank=True, verbose_name='Текст')
    keywords = models.TextField(blank=True, verbose_name='Keywords')
    description = models.TextField(blank=True, verbose_name='Description')
    order = models.IntegerField(default=0, blank=True, verbose_name='Порядок')
    slug = models.SlugField(max_length=500, blank=True, verbose_name='Slug')

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        if self.pk:
            current_article = Article.objects.get(pk=self.pk)
            if self.image:
                try:
                    if current_article.image and current_article.image != self.image:
                        current_article_path_image = Path(current_article.image.path)
                        if current_article_path_image.exists():
                            current_article_path_image.unlink()
                except Article.DoesNotExist:
                    pass

        super().save(*args, **kwargs)


class Application(models.Model):
    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = '-date',

    name = models.CharField(max_length=255, blank=False, verbose_name='Имя')
    company = models.CharField(max_length=255, blank=True, verbose_name='Компания')
    phone = models.CharField(max_length=30, blank=False, verbose_name='Телефон')
    date = models.DateTimeField(auto_now=True, blank=False, verbose_name='Дата поступления')
    status = models.BooleanField(default=False, verbose_name='Обработанная?')
