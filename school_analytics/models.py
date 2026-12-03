from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User, Group


class GradeLevel(models.Model):
    number = models.PositiveSmallIntegerField(
        unique=True,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(11)
        ]
    )

    def __str__(self):
        return f'{self.number}'
    
    class Meta:
        ordering = ['number']


class SchoolClass(models.Model):
    letter = models.CharField(max_length=1)
    grade_level = models.ForeignKey(GradeLevel, on_delete=models.PROTECT, related_name='school_classes')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.grade_level}-{self.letter}" 
    
    
    
    class Meta:
        verbose_name = 'School class'
        verbose_name_plural = 'School classes'
        ordering = ['grade_level', 'letter']


class Student(models.Model):
    last_name = models.CharField(max_length=50)
    first_name = models.CharField(max_length=50)
    # middle_name = models.CharField(max_length=50)

    photo = models.ImageField(blank=True, upload_to='students')
    
    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.PROTECT,
        related_name='students'
    )

    birth_date = models.DateField()

    GENDER_CHOICES = [
        ('M', 'Чоловіча'),
        ('F', 'Жіноча'),
    ]

    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES,
    )

    def __str__(self):
        return f'{self.last_name} {self.first_name}'

    class Meta:
        ordering = ['last_name', 'first_name']


class Subject(models.Model):
    name = models.CharField(max_length=50, unique=True)
    grade_levels = models.ManyToManyField(GradeLevel, related_name='subjects', blank=True)

    def __str__(self):
        return f'{self.name}'
    
    
class TeachingAssignment(models.Model):
    teacher = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='teaching_assignments'
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='teaching_assignments'
    )

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.PROTECT, related_name='grades')
    subject = models.ForeignKey(Subject, on_delete=models.PROTECT, related_name='grades')
    value = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(12)])
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    teacher = models.ForeignKey(User, on_delete=models.PROTECT, related_name='grades')
    
    GRADE_TYPE_CHOICES = [
        ('homework', 'Домашня робота'),
        ('classwork', 'Робота на уроці'),
        ('test', 'Контрольна робота'),
        ('practical', 'Практична робота'),
        ('project', 'Проєкт'),
        ('quiz', 'Тестування'),
        ('presentation', 'Презентація'),
        ('semester', 'Семестрова оцінка'),
        ('annual', 'Річна оцінка'),
    ]

    type = models.CharField(choices=GRADE_TYPE_CHOICES, max_length=25, default='classwork')