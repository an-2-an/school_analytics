from .models import *
from datetime import date
from random import randint

'''
from school_analytics.script_custom import *

create_students()
'''


def create_school_classes(level, letters='АБВ'):
    grade_level = GradeLevel.objects.get(number=level)
    for letter in letters:
        school_class = SchoolClass.objects.create(grade_level=grade_level, letter=letter)
 

students_data = """Петренко Іван Іванович M
Іваненко Петро Петрович M
Сидоренко Олексій Сергійович M
Коваленко Андрій Вікторович M
Шевченко Дмитро Олександрович M
Бондаренко Максим Олегович M
Ткаченко Артем Ігорович M
Кравченко Микита Андрійович M
Мельник Роман Володимирович M
Бойко Кирило Михайлович M
Коваль Денис Євгенович M
Мороз Павло Миколайович M
Лисенко Богдан Юрійович M
Марченко Єгор Дмитрович M
Савченко Ілля Романович M
Руденко Владислав Петрович M
Гончаренко Антон Олегович M
Поліщук Сергій Іванович M
Козак Тимур Русланович M
Ткачук Ярослав Андрійович M
Кузнецов Михайло Сергійович M
Біляєв Артем Володимирович M
Григоренко Данило Олександрович M
Федоренко Костянтин Олегович M
Зайченко Максим Павлович M
Іваненко Анна Іванівна F
Петренко Марія Петрівна F
Сидоренко Олена Сергіївна F
Коваленко Софія Вікторівна F
Шевченко Дарина Олександрівна F
Бондаренко Аліна Олегівна F
Ткаченко Анастасія Ігорівна F
Кравченко Поліна Андріївна F
Мельник Катерина Володимирівна F
Бойко Вікторія Михайлівна F
Коваль Наталія Євгенівна F
Морозенко Юлія Миколаївна F
Лисенко Валерія Юріївна F
Марченко Діана Дмитрівна F
Савченко Ірина Романівна F
Руденко Христина Петрівна F
Гончаренко Ольга Олегівна F
Поліщук Тетяна Іванівна F
Козак Вероніка Русланівна F
Ткачук Аліна Андріївна F
Кузнецова Марина Сергіївна F
Біляєва Анастасія Володимирівна F
Григоренко Ксенія Олександрівна F
Федоренко Єлизавета Олегівна F
Зайченко Поліна Павлівна F
Попенко Діана Михайлівна F
Волкова Арина Сергіївна F
Соколенко Мілана Андріївна F
Лебеденко Христина Олегівна F
Смирнова Єва Дмитрівна F
Орлова Олександра Іванівна F
Ніколенко Вероніка Петрівна F
Романенко Аліса Володимирівна F
Макаренко Софія Миколаївна F
Василенко Поліна Ігорівна F"""


def create_students(level):
    grade_level = GradeLevel.objects.get(number=level)
    school_classes = SchoolClass.objects.filter(grade_level=grade_level)
    year = 2026 - 6 - level
    for line in students_data.split('\n'):
        last_name, first_name, middle_name, gender = line.split()
        school_class = school_classes.order_by('?').first()
        birth_date = date(year=year, month=randint(1, 12), day=randint(1, 25))
        student = Student.objects.create(
            last_name=last_name,
            first_name=first_name,
            middle_name=middle_name,
            gender=gender,
            school_class=school_class,
            birth_date=birth_date
        )
        print(student)


subjects = [
    "Українська мова",
    "Українська література",
    "Зарубіжна література",
    "Англійська мова",
    "Німецька мова",
    "Французька мова",
    "Іспанська мова",
    "Математика",
    "Алгебра",
    "Геометрія",
    "Інформатика",
    "Фізика",
    "Хімія",
    "Біологія",
    "Географія",
    "Історія України",
    "Всесвітня історія",
    "Громадянська освіта",
    "Правознавство",
    "Основи здоров'я",
    "Здоров'я, безпека та добробут",
    "Пізнаємо природу",
    "Довкілля",
    "Природничі науки",
    "Технології",
    "Трудове навчання",
    "Мистецтво",
    "Образотворче мистецтво",
    "Музичне мистецтво",
    "Фізична культура",
    "Захист України",
    "Економіка",
    "Астрономія",
    "Етика",
    "Підприємництво і фінансова грамотність",
    "Основи правознавства",
    "Креслення",
]

subjects_data = [
    {
        'name': 'Українська мова',
        'grade_levels': list(range(1, 12))
    },
    {
        'name': 'Українська література',
        'grade_levels': list(range(5, 12))
    },
    {
        'name': 'Зарубіжна література',
        'grade_levels': list(range(5, 12))
    },
    {
        'name': 'Англійська мова',
        'grade_levels': list(range(1, 12))
    },
    {
        'name': 'Німецька мова',
        'grade_levels': list(range(5, 12))
    },
    {
        'name': 'Французька мова',
        'grade_levels': list(range(5, 12))
    },
    {
        'name': 'Іспанська мова',
        'grade_levels': list(range(5, 12))
    },
    {
        'name': 'Математика',
        'grade_levels': list(range(1, 7))
    },
    {
        'name': 'Алгебра',
        'grade_levels': list(range(7, 12))
    },
    {
        'name': 'Геометрія',
        'grade_levels': list(range(7, 12))
    },
    {
        'name': 'Інформатика',
        'grade_levels': list(range(2, 12))
    },
    {
        'name': 'Фізика',
        'grade_levels': list(range(7, 12))
    },
    {
        'name': 'Хімія',
        'grade_levels': list(range(7, 12))
    },
    {
        'name': 'Біологія',
        'grade_levels': list(range(7, 12))
    },
    {
        'name': 'Географія',
        'grade_levels': list(range(6, 12))
    },
    {
        'name': 'Історія України',
        'grade_levels': list(range(7, 12))
    },
    {
        'name': 'Всесвітня історія',
        'grade_levels': list(range(7, 12))
    },
    {
        'name': 'Громадянська освіта',
        'grade_levels': [10, 11]
    },
    {
        'name': 'Правознавство',
        'grade_levels': [9, 10, 11]
    },
    {
        'name': 'Основи здоров\'я',
        'grade_levels': list(range(5, 10))
    },
    {
        'name': 'Здоров’я, безпека та добробут',
        'grade_levels': list(range(5, 10))
    },
    {
        'name': 'Пізнаємо природу',
        'grade_levels': [5, 6]
    },
    {
        'name': 'Довкілля',
        'grade_levels': [5, 6]
    },
    {
        'name': 'Природничі науки',
        'grade_levels': [10, 11]
    },
    {
        'name': 'Технології',
        'grade_levels': list(range(5, 12))
    },
    {
        'name': 'Трудове навчання',
        'grade_levels': list(range(5, 10))
    },
    {
        'name': 'Мистецтво',
        'grade_levels': list(range(1, 12))
    },
    {
        'name': 'Образотворче мистецтво',
        'grade_levels': [1, 2, 3, 4]
    },
    {
        'name': 'Музичне мистецтво',
        'grade_levels': [1, 2, 3, 4]
    },
    {
        'name': 'Фізична культура',
        'grade_levels': list(range(1, 12))
    },
    {
        'name': 'Захист України',
        'grade_levels': [10, 11]
    },
    {
        'name': 'Економіка',
        'grade_levels': [10, 11]
    },
    {
        'name': 'Астрономія',
        'grade_levels': [11]
    },
    {
        'name': 'Етика',
        'grade_levels': [5, 6]
    },
    {
        'name': 'Підприємництво і фінансова грамотність',
        'grade_levels': [8, 9, 10, 11]
    },
    {
        'name': 'Основи правознавства',
        'grade_levels': [9, 10, 11]
    },
    {
        'name': 'Креслення',
        'grade_levels': [8, 9, 10, 11]
    },
]

def create_subjects():
    for dct in subjects_data:
        subject_name, grade_levels_numbers = dct['name'], dct['grade_levels']

        grade_levels = GradeLevel.objects.filter(
            number__in=grade_levels_numbers
        )
        print(grade_levels, grade_levels_numbers)
        
        subject = Subject.objects.create(
            name=subject_name,
        )

        subject.grade_levels.set(grade_levels)
        print(subject)