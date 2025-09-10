from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Auto
from .forms import AutoForm
from django.urls import reverse_lazy

class AutoListView(ListView):
    model = Auto
    template_name = 'autos_app/auto_list.html'
    context_object_name = 'autos'

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return Auto.objects.filter(
                marca__icontains = query
            ) | Auto.objects.filter(
                modelo__icontains=query
            )
        return Auto.objects.all()

class AutoCreateView(CreateView):
    model = Auto
    form_class = AutoForm
    template_name = 'autos_app/auto_form.html'
    success_url = reverse_lazy('auto_list')

class AutoUpdateView(UpdateView):
    model = Auto
    form_class = AutoForm
    template_name = 'autos_app/auto_form.html'
    success_url = reverse_lazy('auto_list')

class AutoDeleteView(DeleteView):
    model = Auto
    template_name = 'autos_app/auto_confirm_delete.html'
    success_url = reverse_lazy('auto_list')
