
from django.core.exceptions import ValidationError

def validate_avatar_size(file):
    """
    Проверяет, что размер файла аватара не превышает 2 МБ.
    """
    max_size = 2 * 1024 * 1024

    if file.size > max_size:
        raise ValidationError(
            "Размер файла аватара не должен превышать 2 МБ."
        )
