from .models import *
from django.views.generic import ListView, DetailView, TemplateView
from django.db.models import Avg, Count
from pyuca import Collator

class IndexView(TemplateView):
    model = SchoolClass
    template_name = 'school_analytics/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['school_class_list'] = SchoolClass.objects.annotate(
            avg_grade_value=Avg('students__grades__value', default=0.0),
            num_students=Count('students', distinct=True)
        ).order_by('grade_level', 'letter')
        return context


class SchoolClassDetailView(DetailView):
    model = SchoolClass
    # queryset = SchoolClass.objects.

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        students = self.object.students.annotate(
            avg_grade_value=Avg('grades__value', default=0.0)
        )

        collator = Collator()

        students = sorted(
            students,
            key=lambda student: (
                collator.sort_key(student.last_name),
                collator.sort_key(student.first_name)
            )
        )

        context['students'] = students

        context['avg_grade_value'] = (Grade
            .objects
            .filter(student__school_class=self.object)
            .aggregate(avg=Avg('value'))['avg']
        ) or 0.0

        return context


class StudentDetailView(DetailView):
    model = Student