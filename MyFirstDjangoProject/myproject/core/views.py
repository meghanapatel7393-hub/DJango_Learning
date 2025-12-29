from django.shortcuts import render

#normal home page
# def home(request):
    # return render(request, 'core/home.html')

# Passing Data from View → Template
def home(request):
    data = {
        'name': 'Bhavesh',
        'role': 'Django Fresher',
        'skills': ['Python', 'HTML', 'CSS']
    }
    return render(request, 'core/home.html', data)


# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("Hello Django! My first page 🚀")
