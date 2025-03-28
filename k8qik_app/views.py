from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Import forms
from .forms import SignUpForm

# Create your views here.
def home(request):
  return render(request, 'k8qik_app/home.html')


def user_add(request):
    """ Add user """
    form = SignUpForm()
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, ("User added successfully..."))
            return redirect('home')
        else:
            messages.error(request, ("Form not valid, please try again..."))
            return render(request, "k8qik_app/user_add.html", { })
    else:
        return render(request, "k8qik_app/user_add.html", {'form':form})
