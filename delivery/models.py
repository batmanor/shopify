from django.db import models

class Delivery(models.Model):
    name = models.CharField(max_length=250)
    age = models.IntegerField()
    phone = models.CharField(max_length=15)
    salary = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)
    last_modified = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
