from django.db import models
from django.utils import timezone
from django.urls import reverse
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=120)

    def __str__(self):
        return self.name
    

class News(models.Model):
    class Status(models.TextChoices):
        Draft = "DT", "Draft"
        Published = "PB", "Published"

    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120)
    body = models.TextField()
    image = models.ImageField(upload_to='news/images/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=2, choices=Status.choices, default=Status.Draft)
    Category = models.ForeignKey(Category, on_delete=models.CASCADE)

    class Meta:
        ordering = ("-published_at",)

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug or self.title != News.objects.get(pk=self.pk).title if self.pk else None:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('detail', args=[self.slug])
    
    

class Contacts(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(max_length=150)
    message = models.TextField()

    def __str__(self):
        return self.email