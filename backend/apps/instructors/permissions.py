
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

from .models import (
    Instructor,
    Education,
    Qualification,
    Award,
    Certificate,
)


def setup_instructors_group():
    """Создаёт группу и назначает ей необходимые разрешения."""

    group, _ = Group.objects.get_or_create(name="Instructors")

    models_with_edit_access = (
        Education,
        Qualification,
        Award,
        Certificate,
    )
    # преподаватели не получат стандартных разрешений на просмотр, создание, изменение или удаление взысканий.
    permissions = []

    # Преподаватель может просматривать и изменять свою карточку,
    # но не создавать и не удалять её самостоятельно.
    instructor_type = ContentType.objects.get_for_model(Instructor)

    permissions.extend(
        Permission.objects.filter(
            content_type=instructor_type,
            codename__in=(
                "view_instructor",
                "change_instructor",
            ),
        )
    )

    # Профессиональные сведения можно добавлять,
    # просматривать и изменять.
    for model in models_with_edit_access:
        content_type = ContentType.objects.get_for_model(model)

        permissions.extend(
            Permission.objects.filter(
                content_type=content_type,
                codename__in=(
                    f"view_{model._meta.model_name}",
                    f"add_{model._meta.model_name}",
                    f"change_{model._meta.model_name}",
                ),
            )
        )

    # add() не удаляет другие разрешения, назначенные группе.
    group.permissions.add(*permissions)
    # эти разрешения сами по себе не ограничивают преподавателя его собственной карточкой.
    # Это сделаем отдельно в InstructorAdmin.

    return group



def setup_staff_group():
    """
    Создаёт группу Staff и назначает ей
    только разрешения на просмотр преподавателей
    и их профессиональных сведений.
    """

    group, _ = Group.objects.get_or_create(name="Staff")

    models = (
        Instructor,
        Education,
        Qualification,
        Award,
        Certificate,
    )

    permissions = []

    for model in models:
        content_type = ContentType.objects.get_for_model(model)

        model_permissions = Permission.objects.filter(
            content_type=content_type,
            codename=f"view_{model._meta.model_name}",
        )

        permissions.extend(model_permissions)

    # Группа получает только перечисленные разрешения.
    group.permissions.set(permissions)

    return group


