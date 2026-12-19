from django.contrib import admin

from .models import (
    Instructor,
    Education,
    Qualification,
    Award,
    Certificate,
    DisciplinaryAction,
)


admin.site.register(Instructor)
admin.site.register(Education)
admin.site.register(Qualification)
admin.site.register(Award)
admin.site.register(Certificate)
admin.site.register(DisciplinaryAction)

