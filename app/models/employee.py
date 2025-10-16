from dataclasses import dataclass
from datetime import date


@dataclass
class Employee:
    """Representa un empleado en el dominio."""

    id: int | None
    first_name: str
    last_name: str
    email: str
    hire_date: date
    salary: float
