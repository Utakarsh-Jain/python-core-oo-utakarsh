# Employee record with human-readable and developer-friendly representations


class Employee:
    def __init__(self, emp_id: int, name: str, dept: str, salary: int) -> None:
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.salary = salary

    # Return a readable employee description
    def __str__(self) -> str:
        return f"{self.name} ({self.emp_id}) - {self.dept}"

    # Return an unambiguous representation for debugging
    def __repr__(self) -> str:
        return (
            f"Employee(emp_id={self.emp_id}, name={self.name!r}, "
            f"dept={self.dept!r}, salary={self.salary})"
        )
