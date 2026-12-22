from django.contrib import admin

from .models import Category, Comment, News


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]
    search_fields = ["name"]


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "category", "author", "created_at", "updated_at"]
    list_filter = ["category", "created_at"]
    search_fields = ["title", "content", "author__username"]
    readonly_fields = ["created_at", "updated_at"]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ["id", "news", "author", "created_at", "updated_at"]
    list_filter = ["created_at"]
    search_fields = ["content", "author__username", "news__title"]
    readonly_fields = ["created_at", "updated_at"]
