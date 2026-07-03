from django.contrib import admin
from .models import Equipment, Department

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ("name", "manufacturer", "category", "status", "department")
    
    search_fields = ("name", "manufacturer", "serial_number")
    
    list_filter = ("category", "status", "department")
    
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "floor")
    
    search_fields = ("name",)
    
