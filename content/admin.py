from django.contrib import admin
from django.utils.html import format_html

from .models import Page, Variable, Card, Benefit, Client, Questions, Article, Application


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'type', 'order', 'is_active', 'slug')
    list_display_links = ('title',)
    prepopulated_fields = {"slug": ('title',)}


@admin.register(Variable)
class VariableAdmin(admin.ModelAdmin):
    list_display = ('title', 'name', 'order')
    list_display_links = ('title',)
    search_fields = ('title', 'name', 'text')


@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_display_links = ('title',)


@admin.register(Benefit)
class BenefitAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_display_links = ('title',)


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('title', 'get_image', 'order')
    list_display_links = ('title', 'get_image')

    def get_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" style="object-fit: cover;">', obj.image.url)
        else:
            return "Логотип не загружен"

    get_image.short_description = 'Логотип'


@admin.register(Questions)
class QuestionsAdmin(admin.ModelAdmin):
    list_display = ('question', 'order')
    list_display_links = ('question',)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'get_image', 'date')
    list_display_links = ('title', 'get_image')
    prepopulated_fields = {"slug": ('title',)}

    def get_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" style="object-fit: cover;">', obj.image.url)
        else:
            return "Картинка не загружена"

    get_image.short_description = 'Картинка'


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'company', 'date', 'status')
    list_display_links = ('name',)
    list_editable = ('status',)
