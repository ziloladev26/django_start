from django.contrib import admin
from .models import Post, Talaba, Comment

# Register your models here.
admin.site.register(Talaba)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # Ro'yxatda ko'rinadigan ustunlar
    list_display = ('sarlavha', 'slug', 'status', 'yaratilgan_sana')

    # O'ng tomonda filter oynasini chiqaradi
    list_filter = ('status', 'yaratilgan_sana')

    # Yuqorida qidiruv maydonini qo'shadi
    search_fields = ('sarlavha', 'matn')

    # Sarlavha yozilayotganda slug maydonini avtomatik to'ldiradi
    prepopulated_fields = {'slug': ('sarlavha',)}


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("ism", "email", "post", "yaratilgan_sana", "faol")
    list_filter = ("faol", "yaratilgan_sana")
    search_fields = ("ism", "email", "matn")
