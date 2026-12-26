from django.db import models


# Create your models here.
class Faculty(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)

    class Meta:
        db_table = "faculty"

    def __str__(self):
        return self.name    # django.db import models


# Create your models here.

class Kafedra(models.Model):
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='kafedras')
    name = models.CharField(max_length=100, null=False, blank=False)

    class Meta:
        db_table = "kafedra"

    def __str__(self):
        return self.name  #django.db import models

# Create your models here.
class Subject(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    code = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = "subject"

    def __str__(self):
        return self.name



class Teacher(models.Model):
        first_name = models.CharField(max_length=100, null=False, blank=False)
        last_name = models.CharField(max_length=100, null=False, blank=False)
        age = models.IntegerField(null=False, blank=False)
        kafedra = models.ForeignKey(Kafedra,null=True, on_delete=models.SET_NULL)
        subject = models.ForeignKey(Subject,null=True, on_delete=models.CASCADE)

        class Meta:
            db_table = "teacher"

        def __str__(self):
            return f"{self.first_name} {self.last_name}"


class Group(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    faculty = models.ForeignKey(Faculty,null=True, on_delete=models.SET_NULL)


    class Meta:
        db_table = "group"

        def __str__(self):
            return self .name



class Student(models.Model):
    first_name = models.CharField(max_length=100, null=False, blank=False)
    last_name = models.CharField(max_length=100, null=False, blank=False)
    age = models.IntegerField(null=False, blank=False)
    group = models.ForeignKey(Group, null=True,on_delete=models.SET_NULL)
    image = models.ImageField(upload_to='images', null=True)

    class Meta:
        db_table = "student"

        def __str__(self):
            return self .name