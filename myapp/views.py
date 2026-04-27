from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import ExamFormForm


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


@login_required
def exam_form(request):
    if request.method == 'POST':
        form = ExamFormForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'success.html')
    else:
        form = ExamFormForm()

    return render(request, 'exam_form.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('login')
