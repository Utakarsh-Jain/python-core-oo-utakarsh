"""Process delivery route waypoints using immutable tuples."""

import ast


def analyze_route(
    coordinates: list[tuple[float, float]],
) -> tuple[
    tuple[float, float],
    tuple[float, float],
    tuple[float, float, float, float],
]:
    """Return the start, end, and bounding box of a delivery route."""
    if not coordinates:
        raise ValueError("Route must contain at least one waypoint.")

    # Unpack the first and last coordinates.
    start = coordinates[0]
    end = coordinates[-1]

    # Extract latitude and longitude values.
    latitudes = [latitude for latitude, longitude in coordinates]
    longitudes = [longitude for latitude, longitude in coordinates]

    # Calculate the geographical bounding box.
    bounding_box = (
        min(latitudes),
        max(latitudes),
        min(longitudes),
        max(longitudes),
    )

    return start, end, bounding_box


if __name__ == "__main__":
    user_input = input("Enter route coordinates: ")
    coordinates = ast.literal_eval(user_input)

    start, end, bounding_box = analyze_route(coordinates)

    print("Start:", start)
    print("End:", end)
    print("Bounding box:", bounding_box)

    # Demonstrate that tuple values cannot be modified.
    try:
        coordinates[0][0] = 0
    except TypeError:
        print("Tuple modification: TypeError raised (tuples are immutable).")
