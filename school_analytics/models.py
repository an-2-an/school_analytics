from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class SchoolClass(models.Model):
    letter = models.CharField(max_length=1)
    grade = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(11)
        ]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.grade}-{self.letter}" 


class Student(models.Model):
    last_name = models.CharField(max_length=50)
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50)

    photo = models.ImageField(blank=True, upload_to='students')
    
    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.PROTECT,
        related_name='students'
    )

    birth_date = models.DateField()

    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]

    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES,
    )

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

