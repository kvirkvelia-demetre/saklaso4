from django.shortcuts import render, redirect
from .forms import ContactForm
from .models import Contact

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            Contact.objects.create(name=name, email=email, message=message)

            return redirect("success")

    elif request.method == 'GET':
        form = ContactForm()

    context = {
        'form': form
    }

    return render(request, 'contact.html', context)

def success(request):
    template_name = "success.html"
    return render(request, template_name)