from django.contrib import admin
from .models import Employee
# Register your models here.
class EmpAdmin(admin.ModelAdmin):
    list_display=['name','age','sal','add','dept']
admin.site.register(Employee,EmpAdmin)