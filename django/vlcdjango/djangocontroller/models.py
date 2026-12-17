from django.db import models

class ChannelVideo(models.Model):
    title = models.CharField(max_length=255)
    file_address = models.CharField(max_length=255)
    base_weight = models.IntegerField()
    current_weight = models.IntegerField()

class Channel(models.Model):
    name = models.CharField(max_length=255)
    videos = models.JSONField(default=list, blank=False)
