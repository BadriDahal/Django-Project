from django.contrib import admin
from .models import Students, Contact

# Register your models here.
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "age",
        "email",
        "phone",
        "course",
        "is_active",
        "joined_date"
    )
    search_fields = ("name", "email", "phone")
    list_filter = ("email", "age")
admin.site.register(Students,StudentAdmin)
admin.site.register(Contact)



