from .shapes import Shape

def area_of(shape: Shape) -> float:
    """Вычисляет площадь фигуры без знания её типа на этапе компиляции"""
    if not isinstance(shape, Shape):
        raise TypeError("Объект не является фигурой")
    return shape.area()