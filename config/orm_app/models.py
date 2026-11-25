# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models

class Countries(models.Model):
  country_id = models.TextField(primary_key=True)
  country_name = models.TextField()
  region = models.ForeignKey('Regions',models.DO_NOTHING)

  class Meta:
      managed =False
      db_table = 'countries'


class Department(models.Model):
  department_id = models.TextField(primary_key=True)
  department_name = models.TextField()
  location = models.ForeignKey('Locations',models.DO_NOTHING)

  class Meta:
      managed = False
      db_table = 'department'

class Dependents(models.Model):
  dependent_id = models.AutoField(primary_key=True)
  first_name = models.TextField()
  last_name = models.TextField()
  relationship = models.TextField()
  employee = models.ForeignKey('Employees',models.DO_NOTHING)
  class Meta:
      managed = False
      db_table = 'dependents'

class Employees(models.Model):
    employee_id = models.TextField(primary_key=True)
    first_name = models.TextField()
    last_name = models.TextField()
    email = models.TextField()
    phone_number = models.TextField(blank=True,null=True)
    hire_date = models.TextField()
    job= models.ForeignKey('Jobs',models.DO_NOTHING)
    salary=models.TextField()
    manager = models.ForeignKey('Employees',models.DO_NOTHING,blank=True,null=True)
    department = models.ForeignKey('Department',models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'employees'


class Jobs(models.Model):
    job_id = models.TextField(primary_key=True)
    job_title = models.TextField()
    min_salary =models.TextField()
    max_salary = models.TextField()

    class Meta:
        managed = False
        db_table = 'jobs'

class Locations(models.Model):
    location_id = models.AutoField(primary_key=True)
    street_address = models.TextField()
    postal_code = models.TextField(blank=True,null=True)
    city = models.TextField()
    state_prove = models.TextField(blank=True,null=True)
    country = models.ForeignKey('Countries',models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'locations'


class Regions(models.Model):
    region_id = models.TextField(primary_key=True)
    region_name = models.TextField()

    class Meta:
        managed = False
        db_table = 'regions'




















