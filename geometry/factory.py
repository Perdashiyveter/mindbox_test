from geometry.shapes import Circle, Triangle


def area_shape(shape_type: str, *args) -> float:
    shape_type = shape_type.lower()
    if shape_type == "circle":
        shape = Circle(*args)
        return shape.area()
    elif shape_type == "triangle":
        shape = Triangle(*args)
        return shape.area()
    else:
        raise ValueError(f"Неизвестный тип фигуры: {shape_type}")
