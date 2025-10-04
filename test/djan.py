# Django application - test_trigger_django_str_rule.py

from django.db import models
from django.conf import settings

# Configure Django settings if not already configured
if not settings.configured:
    settings.configure(
        INSTALLED_APPS=[
            'django.contrib.contenttypes',
        ],
        DATABASES={
            'default': {
                'ENGINE': 'django.db.backends.sqlite3',
                'NAME': ':memory:',
            }
        }
    )

# ❌ Noncompliant: This model does not define a __str__ method
class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    
    class Meta:
        app_label = 'myapp'

# ❌ Another noncompliant example
class Author(models.Model):
    name = models.CharField(max_length=100)
    birth_date = models.DateField()

# ✅ Compliant: This model has a __str__ method
class Publisher(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    