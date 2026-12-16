from django.db import models

class GymMembership(models.Model):
    Trainer_choices = [
        ('no trainer','no trainer'),
        ('with trainer','with trainer'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    trainer = models.CharField(
        max_length=20,
        choices=Trainer_choices
    )

    def __str__(self):
        return self.name
