from django.db import models
from django import forms
from django.utils.text import slugify
# Create your models here.
class readers(models.Model):
    user_name=models.CharField(max_length=50,unique=True,null=True)
    email=models.EmailField(unique=True,null=True)
    password=models.CharField(max_length=80,null=True)
    againpassword=models.CharField(max_length=80,null=True)

    def __str__(self):
        return self.user_name
class story(models.Model):
    title=models.CharField(max_length=100)
    author=models.ForeignKey(readers,on_delete=models.CASCADE,related_name="stories")
    image=models.ImageField(upload_to="uploads")
    excerpts=models.CharField(max_length=250)
    slug=models.SlugField(null=True)
    date_upload=models.DateTimeField()
    content=models.TextField(max_length=10000)

    def save(self, *args, **kwargs):
        if not self.slug:  # auto-generate only if empty
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

