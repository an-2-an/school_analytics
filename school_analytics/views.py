from .models import *
from django.views.generic import ListView, DetailView
# from pyuca import Collator

class SchoolListView(ListView):
    model = SchoolClass
    template_name = 'school_analytics/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['school_class_list'] = SchoolClass.objects.order_by('letter')
        return context




class SchoolClassDetailView(DetailView):
    model = SchoolClass

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)

    #     students = list(self.object.students.all())

    #     collator = Collator()
    #     students.sort(
    #         key=lambda student: (
    #             collator.sort_key(student.last_name),
    #             collator.sort_key(student.first_name)
    #         )
    #     )

    #     context['students'] = students
    #     return context

