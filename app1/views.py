from django.shortcuts import render,redirect

from app1.models import employee

from app1.forms import employee_form

def employee_details(request):
    data=employee.objects.all()
    form=employee_form()

    if request.method=='POST':
        form=employee_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home_page')

    context={
        'data':data,
        'form':form
    }
    return render(request,'home.html',context)
