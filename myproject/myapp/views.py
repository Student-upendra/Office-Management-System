from django.shortcuts import render, HttpResponse
from .models import Department, Role, Employee
from datetime import datetime
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect


def home(request):
    context = {
        'total_employees': Employee.objects.count(),
        'total_departments': Department.objects.count(),
        'total_roles': Role.objects.count(),
    }
    return render(request, 'home.html', context)


def manage_emp(request, emp_id=None):
    """
    Add or Edit Employee
    If emp_id is None -> Add new employee
    If emp_id exists -> Edit employee
    """
    depts = Department.objects.all()
    roles = Role.objects.all()
    success = False

    if emp_id:
        emp = get_object_or_404(Employee, id=emp_id)
    else:
        emp = None

    if request.method == 'POST':
        first_name = request.POST['first_name'].strip()
        last_name = request.POST['last_name'].strip()
        salary = int(request.POST['salary'])
        bonus = int(request.POST.get('bonus', 0))
        phone = request.POST['phone'].strip()

        # Department
        dept_name = request.POST['dept'].strip()
        location = request.POST.get('location', 'Lucknow').strip()
        dept_obj, created = Department.objects.get_or_create(
            name=dept_name,
            defaults={'location': location}
        )

        # Role
        role_name = request.POST.get('role', '').strip()
        role_obj = None
        if role_name:
            role_obj, created = Role.objects.get_or_create(name=role_name)

        if emp:
            # Update existing employee
            emp.first_name = first_name
            emp.last_name = last_name
            emp.salary = salary
            emp.bonus = bonus
            emp.phone = phone
            emp.dept = dept_obj
            emp.role = role_obj
            emp.save()
        else:
            # Add new employee
            Employee.objects.create(
                first_name=first_name,
                last_name=last_name,
                salary=salary,
                bonus=bonus,
                phone=phone,
                hire_date=datetime.now(),
                dept=dept_obj,
                role=role_obj
            )

        success = True
        return redirect('all_emp')  # Redirect to employee list after save

    context = {
        'depts': depts,
        'roles': roles,
        'emp': emp,
        'success': success
    }
    return render(request, 'manage_emp.html', context)


def all_emp(request):
    emps = Employee.objects.all()
    context = {'emps': emps}
    return render(request, 'all_emp.html', context)


def add_emp(request):
    depts = Department.objects.all()
    roles = Role.objects.all()

    if request.method == 'POST':
        first_name = request.POST['first_name'].strip()
        last_name = request.POST['last_name'].strip()
        salary = int(request.POST['salary'])
        bonus = int(request.POST.get('bonus', 0))
        phone = request.POST['phone'].strip()
        dept_name = request.POST['dept'].strip()
        location = request.POST.get('location', 'Lucknow').strip()
        role_name = request.POST.get('role', '').strip()

        # Department create or get
        dept_obj, created = Department.objects.get_or_create(
            name=dept_name,
            defaults={'location': location}
        )

        # Role create or get
        role_obj = None
        if role_name:
            role_obj, created = Role.objects.get_or_create(name=role_name)

        # Save Employee
        new_emp = Employee(
            first_name=first_name,
            last_name=last_name,
            salary=salary,
            bonus=bonus,
            phone=phone,
            hire_date=datetime.now(),
            dept=dept_obj,
            role=role_obj
        )
        new_emp.save()

        # Redirect to all_emp page after successful save
        return redirect('/all_emp')  # ✅ yeh all_emp.html khol dega

    return render(request, 'add_emp.html', {'depts': depts, 'roles': roles})




def remove_emp(request, emp_id=0):
    if emp_id:
        try:
            emp_to_remove = Employee.objects.get(id=emp_id)
            emp_to_remove.delete()
            # Redirect to all_emp page after deletion
            return redirect('all_emp')  # yaha 'all_emp' aapke urls.py me name='all_emp' hona chahiye
        except Employee.DoesNotExist:
            return HttpResponse('Invalid Employee ID')
    
    emps = Employee.objects.all()
    context = {'emps': emps}
    return render(request, 'remove_emp.html', context)


def filter_emp(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        dept = request.POST.get('dept', '')
        role = request.POST.get('role', '')

        emps = Employee.objects.all()

        if name:
            emps = emps.filter(Q(first_name__icontains=name) | Q(last_name__icontains=name))
        if dept:
            emps = emps.filter(dept__name__icontains=dept)
        if role:
            emps = emps.filter(role__name__icontains=role)

        context = {'emps': emps}
        return render(request, 'all_emp.html', context)

    return render(request, 'filter_emp.html')


def edit_emp(request, emp_id):
    try:
        emp = Employee.objects.get(id=emp_id)
    except Employee.DoesNotExist:
        return HttpResponse('Employee not found!')

    depts = Department.objects.all()
    roles = Role.objects.all()

    if request.method == 'POST':
        emp.first_name = request.POST['first_name']
        emp.last_name = request.POST['last_name']
        emp.salary = int(request.POST['salary'])
        emp.bonus = int(request.POST.get('bonus', 0))
        emp.phone = request.POST['phone']

        dept_name = request.POST['dept']
        dept_obj = Department.objects.filter(name__iexact=dept_name).first()
        if not dept_obj:
            return HttpResponse(f"Department '{dept_name}' does not exist!")
        emp.dept = dept_obj

        role_name = request.POST.get('role', '')
        if role_name:
            role_obj = Role.objects.filter(name__iexact=role_name).first()
            if not role_obj:
                return HttpResponse(f"Role '{role_name}' does not exist!")
            emp.role = role_obj
        else:
            emp.role = None

        emp.save()
        context = {'emp': emp, 'depts': depts, 'roles': roles, 'success': True}
        return render(request, 'edit_emp.html', context)

    context = {'emp': emp, 'depts': depts, 'roles': roles}
    return render(request, 'edit_emp.html', context)
