from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class BookInfo(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    published_date = models.DateField()
    cover_image = models.ImageField(upload_to='book_covers/', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='books', null=True, blank=True)

    def __str__(self):
        return self.title

    
class CustomUser(models.Model):
    username=models.CharField( max_length=150, unique=True)
    password=models.CharField(max_length=128)
    def __str__(self):
        return self.username
    

    