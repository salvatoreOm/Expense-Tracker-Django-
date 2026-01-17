from django.db import models
from django.contrib.auth.models import User

# Create your models here.

#Expense model
class Expense(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    amount = models.IntegerField()
    category = models.CharField(max_length=50)

    # The Date will be auto populated as we don't the user to input it.
    date = models.DateField(auto_now=True)

    # A dunder str method to show the attribute in the admin panel of django
    def __str__(self):
        return self.name