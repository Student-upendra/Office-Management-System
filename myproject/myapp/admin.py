from django.contrib import admin
from .models import Department, Role, Employee

# Department Admin
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'location')
    search_fields = ('name', 'location')
    list_per_page = 10

# Role Admin
@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    list_per_page = 10

# Employee Admin
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'phone', 'dept', 'role', 'salary', 'bonus', 'hire_date')
    list_filter = ('dept', 'role', 'hire_date')
    search_fields = ('first_name', 'last_name', 'phone')
    list_per_page = 10
