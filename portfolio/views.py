from django.views.generic import CreateView, ListView
from .models import Offers, Projects
from .forms import JoinVacancy
from django.http import JsonResponse

class IndexView(CreateView):
    model = Offers 
    form_class = JoinVacancy
    template_name = 'portfolio/index.html'
    success_url = '/' 

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['projects'] = Projects.objects.all().order_by('-id')
        return context
    
    def form_valid(self, form):
        form.save()
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'status': 'ok', 'msg': 'Отправлено!'})
        return super().form_valid(form)

    def form_invalid(self, form):
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'status': 'error', 'errors': form.errors.as_json()}, status=400)
        return super().form_invalid(form)

