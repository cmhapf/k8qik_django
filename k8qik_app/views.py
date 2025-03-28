from django.shortcuts import render

# Create your views here.
def home(request):
  return render(request, 'k8qik_app/home.html')
