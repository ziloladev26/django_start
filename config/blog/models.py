from django.db import models
from django.utils import timezone
from django.template.defaultfilters import slugify


# Create your models here.
class Author(models.Model):
     name = models.CharField(max_length=100,blank=True,null=True)
     age = models.SmallIntegerField(default=0)
def __str__(self):
         return self.name

class Genre(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name


class Book(models.Model):
    name = models.CharField(max_length=100)
    authors = models.ForeignKey(Author,null=True,on_delete=models.CASCADE)
    genre = models.ForeignKey('Genre',null=True,on_delete=models.SET_NULL)

    def __str__(self):
        return self.name



class Post(models.Model):
    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=250,unique=True,blank=True,null=True)
    content = models.TextField()
    authors = models.ForeignKey(Author,null=True,on_delete=models.CASCADE)
    publish_date = models.DateField(default=timezone.now)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title

    def save(self,*args,**kwargs):
        if not self.slug:
           self.slug = slugify(self.title)
           super().save(*args,**kwargs)







