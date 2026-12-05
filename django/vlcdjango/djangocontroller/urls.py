from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("next", views.play_next, name="Play Next"),
    path("previous", views.play_prev, name="Play Previous"),
    path("resume", views.resume, name="Resume Playback"),
    path("pause", views.pause, name="Pause Playback"),
    path("shuffle", views.toggle_shuffle, name="Toggle Shuffle"),
    path("loop", views.toggle_loop, name="Toggle Loop"),
    path("repeat", views.toggle_repeat, name="Toggle Repeat"),
]
