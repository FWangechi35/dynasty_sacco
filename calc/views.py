from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import RegisterForm


def landing(request):
    if request.user.is_authenticated:
        return redirect('home')
    return redirect('login')


@login_required
def home(request):
    return render(request, 'calc/home.html')


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'calc/register.html', {'form': form})


@login_required
def parcels(request):
    return render(request, 'calc/parcels.html')


@login_required
def about(request):
    return render(request, 'calc/about.html')


@login_required
def contacts(request):
    return render(request, 'calc/contacts.html')