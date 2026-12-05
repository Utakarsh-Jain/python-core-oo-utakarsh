# Estimate flooring costs for different room shapes

from flooring.shapes import Shape


def estimate_cost(
    shapes: list[Shape], rate_per_sqm: float
) -> tuple[list[float], float, float]:
    exact_areas = [shape.area() for shape in shapes]

    areas = [round(area, 2) for area in exact_areas]
    total_area = round(sum(exact_areas), 2)
    cost = round(sum(exact_areas) * rate_per_sqm, 2)

    return areas, total_area, cost
