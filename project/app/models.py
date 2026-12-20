from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Item(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items')
    price = models.IntegerField()
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name








class Contact(models.Model):
    name = models.CharField()
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.email

