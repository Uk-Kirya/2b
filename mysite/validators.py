import os

from django.core.exceptions import ValidationError
from defusedxml import ElementTree as ET


MAX_SVG_SIZE = 200 * 1024  # 200 КБ

# Разрешённые SVG-элементы
ALLOWED_TAGS = {
    'svg',
    'g',
    'path',
    'rect',
    'circle',
    'ellipse',
    'line',
    'polyline',
    'polygon',
    'title',
    'desc',
}

# Разрешённые атрибуты
ALLOWED_ATTRIBUTES = {
    'xmlns',
    'viewBox',
    'width',
    'height',
    'x',
    'y',
    'cx',
    'cy',
    'r',
    'rx',
    'ry',
    'd',
    'points',
    'fill',
    'stroke',
    'stroke-width',
    'stroke-linecap',
    'stroke-linejoin',
    'fill-rule',
    'opacity',
    'transform',
}


def validate_svg(file):
    # Проверяем расширение
    if os.path.splitext(file.name)[1].lower() != '.svg':
        raise ValidationError('Разрешены только SVG-файлы.')

    # Проверяем размер
    if file.size > MAX_SVG_SIZE:
        raise ValidationError('Размер SVG не должен превышать 200 КБ.')

    try:
        file.seek(0)
        content = file.read()
        file.seek(0)

        root = ET.fromstring(content)

        # Проверяем корневой элемент
        if root.tag.split('}')[-1] != 'svg':
            raise ValidationError('Некорректный SVG-файл.')

        # Проверяем все элементы и атрибуты
        for element in root.iter():

            tag = element.tag.split('}')[-1]

            if tag not in ALLOWED_TAGS:
                raise ValidationError(
                    f'Недопустимый SVG-элемент: {tag}'
                )

            for attribute in element.attrib:
                attr = attribute.split('}')[-1]

                if attr not in ALLOWED_ATTRIBUTES:
                    raise ValidationError(
                        f'Недопустимый SVG-атрибут: {attr}'
                    )

    except ValidationError:
        raise

    except Exception:
        raise ValidationError('Не удалось прочитать SVG-файл.')

    finally:
        file.seek(0)
