from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

from .models import Module


@login_required
def module_list(request):
    modules = Module.objects.all()
    featured = modules.filter(featured=True)[:3]
    context = {
        'featured_modules': featured,
        'modules': modules,
    }
    return render(request, 'learning/module_list.html', context)


@login_required
def module_detail(request, pk):
    module = get_object_or_404(Module, pk=pk)
    return render(request, 'learning/module_detail.html', {'module': module})
