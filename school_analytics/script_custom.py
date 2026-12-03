from .models import *
from datetime import date
from random import randint, random

from faker import Faker
fake = Faker('uk_UA')

'''
from school_analytics.script_custom import *

create_students()
'''


def create_school_classes(level, letters='АБВ'):
    grade_level = GradeLevel.objects.get(number=level)
    for letter in letters:
        school_class = SchoolClass.objects.create(grade_level=grade_level, letter=letter)
        print(school_class)
        
def create_all_school_classes():
    for i in range(1, 12):
        create_school_classes(i)
 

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

def create_all_students():
    for level in range(1, 12):
        print('GRADE LEVEL', level)
        grade_level = GradeLevel.objects.get(number=level)
        school_classes = SchoolClass.objects.filter(grade_level=grade_level)
        year = 2026 - 6 - level
        number_students = randint(20, 25) * len(school_classes)
        for i in range(number_students):
            r = random()
            if r < 0.5:
                last_name, first_name, gender = fake.last_name_male(), fake.first_name_male(), 'M'
            else:
                last_name, first_name, gender = fake.last_name_female(), fake.first_name_female(), 'F'
            school_class = school_classes.order_by('?').first()
            birth_date = date(year=year, month=randint(1, 12), day=randint(1, 25))
            student = Student.objects.create(
                last_name=last_name,
                first_name=first_name,
                # middle_name=middle_name,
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
        


teachers_data = [
    # Жінки
    {
        'first_name': 'Олена',
        'last_name': 'Іваненко',
        'username': 'olena.ivanenko',
        'email': 'olena.ivanenko@school.edu.ua',
        'subjects': [
            'Українська мова',
            'Математика',
            'Мистецтво',
            'Фізична культура',
        ],
    },
    {
        'first_name': 'Наталія',
        'last_name': 'Петренко',
        'username': 'nataliia.petrenko',
        'email': 'nataliia.petrenko@school.edu.ua',
        'subjects': [
            'Українська мова',
            'Математика',
            'Пізнаємо природу',
            'Мистецтво',
        ],
    },
    {
        'first_name': 'Марія',
        'last_name': 'Коваленко',
        'username': 'mariia.kovalenko',
        'email': 'mariia.kovalenko@school.edu.ua',
        'subjects': [
            'Українська мова',
            'Математика',
            'Образотворче мистецтво',
            'Музичне мистецтво',
        ],
    },
    {
        'first_name': 'Ірина',
        'last_name': 'Шевченко',
        'username': 'iryna.shevchenko',
        'email': 'iryna.shevchenko@school.edu.ua',
        'subjects': [
            'Українська мова',
            'Математика',
            'Технології',
            'Фізична культура',
        ],
    },
    {
        'first_name': 'Тетяна',
        'last_name': 'Бондаренко',
        'username': 'tetiana.bondarenko',
        'email': 'tetiana.bondarenko@school.edu.ua',
        'subjects': [
            'Українська мова',
            'Українська література',
        ],
    },
    {
        'first_name': 'Світлана',
        'last_name': 'Мельник',
        'username': 'svitlana.melnyk',
        'email': 'svitlana.melnyk@school.edu.ua',
        'subjects': [
            'Зарубіжна література',
            'Українська література',
        ],
    },
    {
        'first_name': 'Анна',
        'last_name': 'Ткаченко',
        'username': 'anna.tkachenko',
        'email': 'anna.tkachenko@school.edu.ua',
        'subjects': [
            'Англійська мова',
        ],
    },
    {
        'first_name': 'Катерина',
        'last_name': 'Кравченко',
        'username': 'kateryna.kravchenko',
        'email': 'kateryna.kravchenko@school.edu.ua',
        'subjects': [
            'Німецька мова',
            'Французька мова',
        ],
    },
    {
        'first_name': 'Вікторія',
        'last_name': 'Олійник',
        'username': 'viktoriia.oliinyk',
        'email': 'viktoriia.oliinyk@school.edu.ua',
        'subjects': [
            'Англійська мова',
            'Іспанська мова',
        ],
    },
    {
        'first_name': 'Юлія',
        'last_name': 'Романенко',
        'username': 'yuliia.romanenko',
        'email': 'yuliia.romanenko@school.edu.ua',
        'subjects': [
            'Математика',
            'Алгебра',
            'Геометрія',
        ],
    },
    {
        'first_name': 'Оксана',
        'last_name': 'Лисенко',
        'username': 'oksana.lysenko',
        'email': 'oksana.lysenko@school.edu.ua',
        'subjects': [
            'Біологія',
            'Пізнаємо природу',
            'Довкілля',
            'Природничі науки',
        ],
    },
    {
        'first_name': 'Людмила',
        'last_name': 'Савченко',
        'username': 'liudmyla.savchenko',
        'email': 'liudmyla.savchenko@school.edu.ua',
        'subjects': [
            'Хімія',
            'Природничі науки',
        ],
    },
    {
        'first_name': 'Дарина',
        'last_name': 'Мороз',
        'username': 'daryna.moroz',
        'email': 'daryna.moroz@school.edu.ua',
        'subjects': [
            'Географія',
            'Довкілля',
        ],
    },
    {
        'first_name': 'Анастасія',
        'last_name': 'Павленко',
        'username': 'anastasiia.pavlenko',
        'email': 'anastasiia.pavlenko@school.edu.ua',
        'subjects': [
            'Історія України',
            'Всесвітня історія',
        ],
    },
    {
        'first_name': 'Валентина',
        'last_name': 'Гриценко',
        'username': 'valentyna.hrytsenko',
        'email': 'valentyna.hrytsenko@school.edu.ua',
        'subjects': [
            'Мистецтво',
            'Образотворче мистецтво',
            'Музичне мистецтво',
        ],
    },
    {
        'first_name': 'Софія',
        'last_name': 'Данилюк',
        'username': 'sofiia.danyliuk',
        'email': 'sofiia.danyliuk@school.edu.ua',
        'subjects': [
            'Громадянська освіта',
            'Етика',
            'Основи здоров\'я',
            'Здоров’я, безпека та добробут',
        ],
    },

    # Чоловіки
    {
        'first_name': 'Олександр',
        'last_name': 'Бойко',
        'username': 'oleksandr.boiko',
        'email': 'oleksandr.boiko@school.edu.ua',
        'subjects': [
            'Фізика',
            'Астрономія',
            'Природничі науки',
        ],
    },
    {
        'first_name': 'Андрій',
        'last_name': 'Клименко',
        'username': 'andrii.klymenko',
        'email': 'andrii.klymenko@school.edu.ua',
        'subjects': [
            'Інформатика',
        ],
    },
    {
        'first_name': 'Сергій',
        'last_name': 'Козак',
        'username': 'serhii.kozak',
        'email': 'serhii.kozak@school.edu.ua',
        'subjects': [
            'Математика',
            'Алгебра',
            'Геометрія',
        ],
    },
    {
        'first_name': 'Дмитро',
        'last_name': 'Мазур',
        'username': 'dmytro.mazur',
        'email': 'dmytro.mazur@school.edu.ua',
        'subjects': [
            'Хімія',
            'Біологія',
        ],
    },
    {
        'first_name': 'Володимир',
        'last_name': 'Сидоренко',
        'username': 'volodymyr.sydorenko',
        'email': 'volodymyr.sydorenko@school.edu.ua',
        'subjects': [
            'Історія України',
            'Всесвітня історія',
            'Громадянська освіта',
        ],
    },
    {
        'first_name': 'Максим',
        'last_name': 'Захарченко',
        'username': 'maksym.zakharchenko',
        'email': 'maksym.zakharchenko@school.edu.ua',
        'subjects': [
            'Фізична культура',
            'Захист України',
        ],
    },
    {
        'first_name': 'Ігор',
        'last_name': 'Пономаренко',
        'username': 'ihor.ponomarenko',
        'email': 'ihor.ponomarenko@school.edu.ua',
        'subjects': [
            'Технології',
            'Трудове навчання',
            'Креслення',
        ],
    },
    {
        'first_name': 'Роман',
        'last_name': 'Кириленко',
        'username': 'roman.kyrylenko',
        'email': 'roman.kyrylenko@school.edu.ua',
        'subjects': [
            'Правознавство',
            'Основи правознавства',
            'Громадянська освіта',
        ],
    },
    {
        'first_name': 'Михайло',
        'last_name': 'Білик',
        'username': 'mykhailo.bilyk',
        'email': 'mykhailo.bilyk@school.edu.ua',
        'subjects': [
            'Економіка',
            'Підприємництво і фінансова грамотність',
        ],
    },
    {
        'first_name': 'Віталій',
        'last_name': 'Терещенко',
        'username': 'vitalii.tereshchenko',
        'email': 'vitalii.tereshchenko@school.edu.ua',
        'subjects': [
            'Англійська мова',
            'Фізична культура',
        ],
    },
    {
        'first_name': 'Павло',
        'last_name': 'Гончаренко',
        'username': 'pavlo.honcharenko',
        'email': 'pavlo.honcharenko@school.edu.ua',
        'subjects': [
            'Українська мова',
            'Українська література',
            'Зарубіжна література',
        ],
    },
    {
        'first_name': 'Євген',
        'last_name': 'Марченко',
        'username': 'yevhen.marchenko',
        'email': 'yevhen.marchenko@school.edu.ua',
        'subjects': [
            'Географія',
            'Біологія',
            'Довкілля',
        ],
    },
    {
        'first_name': 'Богдан',
        'last_name': 'Руденко',
        'username': 'bohdan.rudenko',
        'email': 'bohdan.rudenko@school.edu.ua',
        'subjects': [
            'Фізична культура',
            'Захист України',
        ],
    },
    {
        'first_name': 'Тарас',
        'last_name': 'Ковальчук',
        'username': 'taras.kovalchuk',
        'email': 'taras.kovalchuk@school.edu.ua',
        'subjects': [
            'Технології',
            'Трудове навчання',
            'Креслення',
        ],
    },
    {
        'first_name': 'Артем',
        'last_name': 'Дорошенко',
        'username': 'artem.doroshenko',
        'email': 'artem.doroshenko@school.edu.ua',
        'subjects': [
            'Інформатика',
            'Математика',
        ],
    },
    {
        'first_name': 'Василь',
        'last_name': 'Семенюк',
        'username': 'vasyl.semeniuk',
        'email': 'vasyl.semeniuk@school.edu.ua',
        'subjects': [
            'Мистецтво',
            'Музичне мистецтво',
        ],
    },
]


def create_teachers():
    teachers_group = Group.objects.get(name='teachers')
    for item in teachers_data:
        user = User.objects.create_user(
            username=item['username'],
            first_name=item['first_name'],
            last_name=item['last_name'],
            email=item['email'],
            password='123'
        )
        user.groups.add(teachers_group)
        print(user)
        

def create_teaching_assignments():
    for teacher_data in teachers_data:
        teacher = User.objects.get(
            username=teacher_data['username'],
        )

        for subject_name in teacher_data['subjects']:
            subject = Subject.objects.get(name=subject_name)

            TeachingAssignment.objects.get_or_create(
                teacher=teacher,
                subject=subject
            )
            print(teacher, subject)

    print('Teaching assignments created successfully!')
    
    
def add_random_grade():
    student = Student.objects.order_by('?').first()
    school_class = student.school_class
    grade_level = school_class.grade_level
    subjects = grade_level.subjects.order_by('?')
    subject = subjects.first()
    teachers = User.objects.filter(teaching_assignments__subject=subject).order_by('?')
    teacher = teachers.first()
    # print(student)
    # print(school_class)
    # print(grade_level)
    # print(subjects)
    # print(subject)
    # print(teachers)
    new_grade = Grade.objects.create(
        student=student,
        subject=subject,
        value=randint(4, 12),
        date=date.today(),
        teacher=teacher,
        type='classwork'
    )
    print(new_grade)
    