from django.shortcuts import render

# Create your views here.
def student_form(request):
    context={}
    if request.method=='POST':
        name=request.POST.get('name')
        age=request.POST.get('age')
        email=request.POST.get('email')
        message=request.POST.get('message')
        context = {
            'name': name,
            'email': email,
            'age': age,
            'message': message
        }

    return render(request, 'studentform.html', context)