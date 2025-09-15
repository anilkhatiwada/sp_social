from django.db import models

class Post(models.Model):
    user_id = models.IntegerField()  
    content = models.TextField(blank=True, null=True)
    media_url = models.URLField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    deleated_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.content
