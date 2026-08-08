from django.contrib import admin
from . models import Student, Yonalish
# Register your models here.


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id','name','fam']

@admin.register(Yonalish)
class YonalishAdmin(admin.ModelAdmin):
    list_display = ['id','name']
    
