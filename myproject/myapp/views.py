from django.shortcuts import render, HttpResponse
from .models import Department, Role, Employee
from datetime import datetime
from django.db.models import Q

def home(request):
    return render(request, 'home.html')


def all_emp(request):
    emps = Employee.objects.all()
    context = {
        'emps': emps
    }
    print(context)
    return render(request, 'all_emp.html', context)


def add_emp(request):
    if request.method=='POST':
     first_name=request.POST['first_name']
     last_name = request.POST['last_name']
     salary = int(request.POST['salary'])
     bonus = int(request.POST['bonus'])
     dept = int(request.POST['dept'])
     role = int(request.POST['role'])
     new_emp = Employee(first_name=first_name,last_name=last_name,salary=salary,bonus=bonus,dept_id=dept,role_id=role,hire_date=datetime.now())
     new_emp.save()
     return HttpResponse('Employee added Successfull')
    elif request.method=='GET':
        return render(request, 'add_emp.html')
    else:
        return HttpResponse('Has been not added')

def remove_emp(request ,emp_id = 0):
    if emp_id:
        try:
            emp_to_be_removed=Employee.objects.get(id=emp_id)
            emp_to_be_removed.delete()
            return HttpResponse ('Employee removed successfull')
            pass
        except:
            return HttpResponse('please Enter Valid Emp_id')
    emps = Employee.objects.all()
    context = {
        'emps': emps
    }
    print(context)
    return render(request, 'remove_emp.html',context)



def filter_emp(request):
        if request.method == 'POST':
            name = request.POST['name']
            dept = request.POST['dept']
            role = request.POST['role']

            emps = Employee.objects.all()

            if name:
                emps = emps.filter(
                    Q(first_name__icontains=name) |
                    Q(last_name__icontains=name)
                )

            if dept:
                emps = emps.filter(dept__name__icontains=dept)

            if role:
                emps = emps.filter(role__name__icontains=role)

            context = {
                'emps': emps
            }
            return render(request,'all_emp.html', context)

        elif request.method == 'GET':
            return render(request, 'filter_emp.html')

        else:
            return HttpResponse("An exception occurred.")




