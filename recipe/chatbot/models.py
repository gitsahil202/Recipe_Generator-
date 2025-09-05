from django.db import models

# Create your models here.
class RecipeModel(models.Model):
    title=models.CharField(max_length=40)
    ingredients=models.TextField(default="")
    recipe=models.TextField()
    approximate_time=models.IntegerField()
    date_created=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title