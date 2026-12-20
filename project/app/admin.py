from django.contrib import admin
from .models import Category, Item, Contact

class ItemInline(admin.StackedInline):
    model = Item
    extra = 0

class ItemInLine(admin.TabularInline):
    model = Item
    extra = 0

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name', 'id')
    ordering = ('-id',)
    inlines = [ItemInline]

class ItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price')
    search_fields = ('name', 'id')
    ordering = ('-id',)
    autocomplete_fields = ['category']
    fields = ('id','price',)

admin.site.register(Category, CategoryAdmin)
admin.site.register(Item, ItemAdmin)
admin.site.register(Contact)
