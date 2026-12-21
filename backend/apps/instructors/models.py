from django.conf import settings
from django.db import models


def certificate_file_path(instance, filename):
    return (
        f"instructors/{instance.instructor_id}/"
        f"certificates/{filename}"
    )


class Instructor(models.Model):
    """Профессиональная карточка инструктора."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="instructor",
        verbose_name="Пользователь",
    )

    last_name = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Фамилия",
    )
    first_name = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Имя",
    )
    middle_name = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Отчество",
    )

    position = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Должность",
    )
    direction = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Направление преподавания",
    )
    teaching_start_date = models.DateField(
        null=True,
        blank=True,
        verbose_name="Начало педагогической деятельности",
    )
    description = models.TextField(
        blank=True,
        verbose_name="О себе и профессиональной деятельности",
    )

    class Meta:
        verbose_name = "Преподаватель"
        verbose_name_plural = "Преподаватели"
        ordering = ["last_name", "first_name"]

    def __str__(self):
        full_name = " ".join(
            part
            for part in (
                self.last_name,
                self.first_name,
                self.middle_name,
            )
            if part
        )
        return full_name or self.user.get_username()


class Education(models.Model):
    """Образование преподавателя."""

    instructor = models.ForeignKey(
        Instructor,
        on_delete=models.CASCADE,
        related_name="educations",
        verbose_name="Преподаватель",
    )

    institution = models.CharField(
        max_length=255,
        verbose_name="Учебное заведение",
    )

    specialty = models.CharField(
        max_length=255,
        verbose_name="Специальность",
    )

    qualification = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Присвоенная квалификация",
    )

    graduation_year = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        verbose_name="Год окончания",
    )

    description = models.TextField(
        blank=True,
        verbose_name="Дополнительная информация",
    )

    class Meta:
        verbose_name = "Образование"
        verbose_name_plural = "Образование"

    def __str__(self):
        return f"{self.institution} — {self.specialty}"


class Qualification(models.Model):
    """Профессиональная квалификация преподавателя."""

    instructor = models.ForeignKey(
        Instructor,
        on_delete=models.CASCADE,
        related_name="qualifications",
        verbose_name="Преподаватель",
    )

    name = models.CharField(
        max_length=255,
        verbose_name="Квалификация",
    )

    organization = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Организация, присвоившая квалификацию",
    )

    issue_date = models.DateField(
        null=True,
        blank=True,
        verbose_name="Дата присвоения",
    )

    description = models.TextField(
        blank=True,
        verbose_name="Описание",
    )

    class Meta:
        verbose_name = "Квалификация"
        verbose_name_plural = "Квалификации"

    def __str__(self):
        return self.name


class Award(models.Model):
    """Награды и достижения преподавателя."""

    instructor = models.ForeignKey(
        Instructor,
        on_delete=models.CASCADE,
        related_name="awards",
        verbose_name="Преподаватель",
    )

    title = models.CharField(
        max_length=255,
        verbose_name="Название награды",
    )

    issuer = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Кем выдана",
    )

    date_received = models.DateField(
        null=True,
        blank=True,
        verbose_name="Дата получения",
    )

    description = models.TextField(
        blank=True,
        verbose_name="Описание",
    )

    class Meta:
        verbose_name = "Награда"
        verbose_name_plural = "Награды"

    def __str__(self):
        return self.title


class Certificate(models.Model):
    """Сертификаты и документы преподавателя."""

    instructor = models.ForeignKey(
        Instructor,
        on_delete=models.CASCADE,
        related_name="certificates",
        verbose_name="Преподаватель",
    )

    title = models.CharField(
        max_length=255,
        verbose_name="Название документа",
    )

    issuer = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Кем выдан",
    )

    certificate_number = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Номер документа",
    )

    issue_date = models.DateField(
        null=True,
        blank=True,
        verbose_name="Дата выдачи",
    )

    expiry_date = models.DateField(
        null=True,
        blank=True,
        verbose_name="Срок действия до",
    )

    file = models.FileField(
        upload_to=certificate_file_path,
        blank=True,
        verbose_name="Файл документа",
    )

    description = models.TextField(
        blank=True,
        verbose_name="Описание",
    )

    class Meta:
        verbose_name = "Сертификат или документ"
        verbose_name_plural = "Сертификаты и документы"

    def __str__(self):
        return self.title



class DisciplinaryAction(models.Model):
    """Дисциплинарные взыскания преподавателя."""

    class Status(models.TextChoices):
        ACTIVE = "active", "Действует"
        REMOVED = "removed", "Снято досрочно"
        EXPIRED = "expired", "Срок действия истёк"

    instructor = models.ForeignKey(
        Instructor,
        on_delete=models.CASCADE,
        related_name="disciplinary_actions",
        verbose_name="Преподаватель",
    )

    title = models.CharField(
        max_length=255,
        verbose_name="Вид взыскания",
    )

    reason = models.TextField(
        verbose_name="Основание взыскания",
    )

    document_number = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Номер приказа",
    )

    date_issued = models.DateField(
        verbose_name="Дата вынесения",
    )

    expiry_date = models.DateField(
        null=True,
        blank=True,
        verbose_name="Дата окончания действия",
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE,
        verbose_name="Статус",
    )

    description = models.TextField(
        blank=True,
        verbose_name="Дополнительные сведения",
    )

    class Meta:
        verbose_name = "Дисциплинарное взыскание"
        verbose_name_plural = "Дисциплинарные взыскания"
        ordering = ["-date_issued"]

    def __str__(self):
        return f"{self.title} — {self.instructor}"

