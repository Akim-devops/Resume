from django.views.generic import CreateView
from .models import Offers
from .forms import JoinVacancy


class IndexView(CreateView):
    template_name = 'portfolio/index.html'
    form_class = JoinVacancy
    success_url = '/' 

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
