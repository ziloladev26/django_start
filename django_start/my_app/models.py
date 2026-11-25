from django.db import models
from django.urls import reverse
from django.utils.text import slugify


# Create your models here.

class Talaba(models.Model):
    ism = models.CharField(max_length=100)
    yosh = models.IntegerField()
    kurs = models.CharField(max_length=50)

    def __str__(self):
        return self.ism


# 1. Custom Model Manager
class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status='published')


class Post(models.Model):
    STATUS_CHOICES = (
        ('draft', 'Qoralama'),
        ('published', 'Chop etilgan'),
    )

    sarlavha = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, default='birinchi-post')  # URL uchun chiroyli nom
    matn = models.TextField()
    yaratilgan_sana = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')

    # Manager'larni ulash
    objects = models.Manager()  # Standart manager (hamma postlar uchun)
    published = PublishedManager()  # Maxsus manager (faqat chop etilganlar uchun)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.sarlavha) or "post"
            slug = base_slug
            counter = 1
            while Post.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.sarlavha

    # 2. Har bir postning aniq URL manzilini qaytaruvchi metod
    def get_absolute_url(self):
        return reverse('post_detail', args=[self.slug])


class Comment(models.Model):
    post = models.ForeignKey(
        Post, on_delete=models.CASCADE, related_name="comments"
    )
    ism = models.CharField(max_length=80)
    email = models.EmailField()
    matn = models.TextField()
    yaratilgan_sana = models.DateTimeField(auto_now_add=True)
    faol = models.BooleanField(default=True)

    class Meta:
        ordering = ["yaratilgan_sana"]

    def __str__(self):
        return f"{self.ism} qoldirgan izoh ({self.post})"
