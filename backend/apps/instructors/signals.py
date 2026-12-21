# автоматическое создание карточки преподавателя при добавлении пользователя в группу Instructors.
# используем сигнал Django m2m_changed, который тслеживает изменения связи между пользователями и группами.
# предусмотрены оба варианта назначения группы:
# - через пользователя: user.groups.add(group);
# - через группу: group.user_set.add(user).

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.db.models.signals import m2m_changed
from django.dispatch import receiver

from .models import Instructor


User = get_user_model()


@receiver(m2m_changed, sender=User.groups.through)
def manage_instructor_profile(
    sender,
    instance,
    action,
    reverse,
    model,
    pk_set,
    **kwargs,
):
    """
    Создаёт карточку преподавателя при добавлении
    пользователя в группу Instructors.

    При удалении пользователя из группы карточка сохраняется.
    """

    if action != "post_add":
        return

    if reverse:
        # Обработка добавления пользователей в группу
        # через Group.user_set.add(...)
        users = instance.user_set.filter(pk__in=pk_set)
    else:
        # Обработка добавления группы пользователю
        users = [instance]

    instructor_group = Group.objects.filter(name="Instructors").first()

    if instructor_group is None:
        return

    for user in users:
        if instructor_group in user.groups.all():
            Instructor.objects.get_or_create(user=user)    # нельзя создать повторную карточку
