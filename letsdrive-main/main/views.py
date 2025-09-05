from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'home.html')

def login_view(request):
    error_message = "Wrong ID or password. Please contact admin."

    if request.method == "POST":
        # No matter what the user submits, show the error
        return render(request, 'login.html', {'error': error_message})

    return render(request, 'login.html')

def about(request):
    return render(request, 'about.html')

def privacypolicy(request):
    return render(request, 'privacypolicy.html')

def tnc(request):
    return render(request, 't&c.html')