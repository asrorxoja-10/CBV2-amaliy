from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Maqola

class MaqolaListView(ListView):
    model = Maqola
    template_name = 'main/kitob_list.html'
    context_object_name = 'kitoblar'

class MaqolaDetailView(DetailView):
    model = Maqola
    template_name = 'main/kitob_detail.html'
    context_object_name = 'kitob'

class MaqolaCreateView(LoginRequiredMixin, CreateView):
    model = Maqola
    fields = ['nomi', 'muallif', 'yili']
    template_name = 'main/kitob_form.html'
    login_url = 'login'

class MaqolaUpdateView(LoginRequiredMixin, UpdateView):
    model = Maqola
    fields = ['nomi', 'muallif', 'yili']
    template_name = 'main/kitob_form.html'

class MaqolaDeleteView(DeleteView):
    model = Maqola
    template_name = 'main/kitob_confirm_delete.html'
    success_url = reverse_lazy('kitob_list')