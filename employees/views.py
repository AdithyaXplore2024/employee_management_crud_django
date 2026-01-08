from django.shortcuts import render, redirect
from .models import Employee
from .forms import EmployeeForm

def employee_list(request):
    query = request.GET.get('search', '')
    employees = Employee.objects.filter(name__icontains=query)
    return render(request, 'employees/employee_list.html', {'employees': employees})

def employee_form(request, id=0):
    if request.method == 'GET':
        form = EmployeeForm(instance=Employee.objects.get(pk=id)) if id else EmployeeForm()
    else:
        form = EmployeeForm(request.POST, instance=Employee.objects.get(pk=id) if id else None)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    return render(request, 'employees/employee_form.html', {'form': form})

def employee_delete(request, id):
    employee = Employee.objects.get(pk=id)
    employee.delete()
    return redirect('employee_list')
