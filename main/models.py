from django.db import models

class UploadedFile(models.Model):
    filename = models.CharField(max_length=200)

    def __str__(self):
        return self.filename
