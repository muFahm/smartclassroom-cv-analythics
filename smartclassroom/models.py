from django.db import models

class EmotionLog(models.Model):
    nama = models.CharField(max_length=100)
    emosi = models.CharField(max_length=50)
    waktu = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama} - {self.emosi}"