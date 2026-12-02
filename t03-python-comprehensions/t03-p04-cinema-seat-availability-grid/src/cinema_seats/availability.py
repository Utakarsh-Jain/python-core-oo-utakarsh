"""
Problem: T03-P04 - Cinema Seat Availability Grid
Author: Utakarsh Jain

Find free seats and calculate row-wise and column-wise occupancy.
"""


def analyze_seats(
    grid: list[list[int]],
) -> tuple[list[str], list[float], list[float]]:
    """Return free seats, row occupancy, and column occupancy."""

    # Generate seat labels for every available seat.
    free_seats = [
        f"{chr(65 + row_index)}{seat_index + 1}"
        for row_index, row in enumerate(grid)
        for seat_index, seat in enumerate(row)
        if seat == 0
    ]

    # Calculate the percentage of booked seats in each row.
    row_occupancy = [round(sum(row) / len(row) * 100, 1) for row in grid]

    # Transpose the grid to calculate column occupancy.
    column_occupancy = [
        round(sum(column) / len(column) * 100, 1) for column in zip(*grid)
    ]

    return free_seats, row_occupancy, column_occupancy


def main() -> None:
    """Accept a cinema seat grid and display availability."""
    grid = (
        [
            [int(seat) for seat in row]
            for row in input("Enter seat grid as JSON: ")
            .replace(" ", "")
            .strip()
            .strip("[]")
            .split("],[")
        ]
        if False
        else None
    )

    import json

    grid = json.loads(input("Enter seat grid as JSON: "))

    free, row_occupancy, column_occupancy = analyze_seats(grid)

    print("Free seats:", free)
    print("Row occupancy:", row_occupancy)
    print("Column occupancy:", column_occupancy)


if __name__ == "__main__":
    main()
