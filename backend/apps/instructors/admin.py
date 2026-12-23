
from django.contrib import admin

from .models import (
    Instructor,
    Education,
    Qualification,
    Award,
    Certificate,
    DisciplinaryAction,
)


class ReadOnlyInlineMixin:
    """Делает Inline доступным только для просмотра."""

    def get_readonly_fields(self, request, obj=None):
        if not self.has_change_permission(request, obj):
            return tuple(
                field.name
                for field in self.model._meta.fields
                if not field.primary_key
            )

        return super().get_readonly_fields(request, obj)


class EducationInline(ReadOnlyInlineMixin, admin.TabularInline):
    model = Education
    extra = 0


class QualificationInline(ReadOnlyInlineMixin, admin.TabularInline):
    model = Qualification
    extra = 0


class AwardInline(ReadOnlyInlineMixin, admin.TabularInline):
    model = Award
    extra = 0


class CertificateInline(ReadOnlyInlineMixin, admin.TabularInline):
    model = Certificate
    extra = 0


class DisciplinaryActionInline(admin.TabularInline):
    model = DisciplinaryAction
    extra = 0

    fields = (
        "title",
        "reason",
        "document_number",
        "date_issued",
        "expiry_date",
        "status",
        "description",
    )

    def has_view_permission(self, request, obj=None):
        return (
            request.user.is_superuser
            or request.user.has_perm(
                "instructors.view_disciplinaryaction"
            )
            or request.user.has_perm(
                "instructors.change_disciplinaryaction"
            )
        )

    def has_add_permission(self, request, obj=None):
        return (
            request.user.is_superuser
            or request.user.has_perm(
                "instructors.add_disciplinaryaction"
            )
        )

    def has_change_permission(self, request, obj=None):
        return (
            request.user.is_superuser
            or request.user.has_perm(
                "instructors.change_disciplinaryaction"
            )
        )

    def has_delete_permission(self, request, obj=None):
        return (
            request.user.is_superuser
            or request.user.has_perm(
                "instructors.delete_disciplinaryaction"
            )
        )


@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "position",
        "direction",
        "teaching_start_date",
    )

    search_fields = (
        "last_name",
        "first_name",
        "middle_name",
        "position",
        "direction",
    )

    list_filter = (
        "position",
        "direction",
    )

    ordering = (
        "last_name",
        "first_name",
    )

    fieldsets = (
        (
            "Учетная запись",
            {
                "fields": ("user",),
            },
        ),
        (
            "Личные данные",
            {
                "fields": (
                    ("last_name", "first_name", "middle_name"),
                ),
            },
        ),
        (
            "Профессиональная деятельность",
            {
                "fields": (
                    ("position", "direction"),
                    "teaching_start_date",
                    "description",
                ),
            },
        ),
    )

    inlines = [
        EducationInline,
        QualificationInline,
        AwardInline,
        CertificateInline,
        DisciplinaryActionInline,
    ]

    def get_readonly_fields(self, request, obj=None):
        if not self.has_change_permission(request, obj):
            return tuple(
                field.name
                for field in self.model._meta.fields
                if not field.primary_key
            )

        return super().get_readonly_fields(request, obj)

    @admin.display(description="ФИО", ordering="last_name")
    def full_name(self, obj):
        return " ".join(
            part
            for part in (
                obj.last_name,
                obj.first_name,
                obj.middle_name,
            )
            if part
        )
