from django.db import models

class Dish(models.Model):
    nomi = models.CharField(max_length=200)
    tavsifi = models.TextField()
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    mavjudligi = models.CharField(max_length=60,
        choices=[
            ('Ha', 'Ha'),
            ('Yoq', 'Yoq')

        ], default='Ha'
    )
    kategoriyasi = models.CharField(max_length=50,
        choices=[
            ('Salatlar', 'Salatlar'),
            ('Asosiy taomlar', 'Asosiy taomlar'),
            ('Shirinliklar', 'Shirinliklar'),
            ('Ichimliklar', 'Ichimliklar'),
        ]
    )
    image = models.ImageField(upload_to='images/', blank=True, null=True)

    def __str__(self):
        return self.nomi
    