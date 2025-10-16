from typing import Iterable, Optional

from app.database import get_connection
from app.models.employee import Employee


def _row_to_employee(row: tuple) -> Employee:
    return Employee(
        id=row[0],
        first_name=row[1],
        last_name=row[2],
        email=row[3],
        hire_date=row[4],
        salary=float(row[5]),
    )


def find_all() -> Iterable[Employee]:
    query = "SELECT id, first_name, last_name, email, hire_date, salary FROM employees ORDER BY id DESC"
    with get_connection() as conn:
        cur = conn.cursor()
        try:
            cur.execute(query)
            rows = cur.fetchall()
            return [_row_to_employee(row) for row in rows]
        finally:
            cur.close()


def find_by_id(employee_id: int) -> Optional[Employee]:
    query = "SELECT id, first_name, last_name, email, hire_date, salary FROM employees WHERE id = %s"
    with get_connection() as conn:
        cur = conn.cursor()
        try:
            cur.execute(query, (employee_id,))
            row = cur.fetchone()
            return _row_to_employee(row) if row else None
        finally:
            cur.close()


def create(employee: Employee) -> int:
    query = """
        INSERT INTO employees (first_name, last_name, email, hire_date, salary)
        VALUES (%s, %s, %s, %s, %s)
    """
    with get_connection() as conn:
        cur = conn.cursor()
        try:
            cur.execute(
                query,
                (
                    employee.first_name,
                    employee.last_name,
                    employee.email,
                    employee.hire_date,
                    employee.salary,
                ),
            )
            return cur.lastrowid
        finally:
            cur.close()


def update(employee: Employee) -> None:
    if employee.id is None:
        raise ValueError("El empleado a actualizar debe tener ID.")

    query = """
        UPDATE employees
        SET first_name = %s,
            last_name = %s,
            email = %s,
            hire_date = %s,
            salary = %s
        WHERE id = %s
    """
    with get_connection() as conn:
        cur = conn.cursor()
        try:
            cur.execute(
                query,
                (
                    employee.first_name,
                    employee.last_name,
                    employee.email,
                    employee.hire_date,
                    employee.salary,
                    employee.id,
                ),
            )
        finally:
            cur.close()


def delete(employee_id: int) -> None:
    query = "DELETE FROM employees WHERE id = %s"
    with get_connection() as conn:
        cur = conn.cursor()
        try:
            cur.execute(query, (employee_id,))
        finally:
            cur.close()
