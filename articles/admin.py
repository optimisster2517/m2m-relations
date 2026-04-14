from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet

from .models import Article, Tag, Scope


class ScopeInlineFormset(BaseInlineFormSet):

    def clean(self):
        main_count = 0
        has_scopes = False
        
        for form in self.forms:
            # Пропускаем пустые формы и формы для удаления
            if form.cleaned_data.get('DELETE', False):
                continue
            
            # Проверяем, заполнена ли форма
            if form.cleaned_data and form.cleaned_data.get('tag'):
                has_scopes = True
                if form.cleaned_data.get('is_main'):
                    main_count += 1
        
        # Валидация: должен быть ровно один основной раздел, если есть разделы
        if has_scopes:
            if main_count == 0:
                raise ValidationError('Необходимо выбрать один основной раздел')
            elif main_count > 1:
                raise ValidationError('Основным может быть только один раздел')
        
        return super().clean()


class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormset
    extra = 1


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'published_at']
    list_filter = ['published_at']
    inlines = [ScopeInline]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']
