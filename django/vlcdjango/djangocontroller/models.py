from django.db import models

class ChannelVideo(models.Model):
    title = models.CharField(max_length=255)
    file_address = models.CharField(max_length=255)
    base_weight = models.IntegerField()
    current_weight = models.IntegerField()
