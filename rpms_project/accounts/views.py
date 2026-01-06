from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignUpForm

from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignUpForm
from .models import Profile

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            # 1. Save the User object
            user = form.save()
            
            # 2. Get the age from the form
            user_age = form.cleaned_data.get('age')
            
            # 3. Create the Profile with that age
            Profile.objects.create(user=user, age=user_age)
            
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})