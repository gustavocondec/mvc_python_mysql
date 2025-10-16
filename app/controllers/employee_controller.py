from datetime import datetime

from flask import Blueprint, redirect, render_template, request, url_for

from app.models.employee import Employee
from app.repositories import employee_repository


employee_bp = Blueprint("employees", __name__)


def _build_employee_from_request(employee_id: int | None = None) -> Employee:
    """Crea un objeto Employee a partir de los datos del formulario."""
    try:
        hire_date = datetime.strptime(request.form["hire_date"], "%Y-%m-%d").date()
    except (KeyError, ValueError) as exc:
        raise ValueError("Fecha de contratación inválida. Usa el formato YYYY-MM-DD.") from exc

    salary_raw = request.form.get("salary")
    try:
        salary = float(salary_raw)
    except (TypeError, ValueError) as exc:
        raise ValueError("El salario debe ser numérico.") from exc

    return Employee(
        id=employee_id,
        first_name=request.form.get("first_name", "").strip(),
        last_name=request.form.get("last_name", "").strip(),
        email=request.form.get("email", "").strip(),
        hire_date=hire_date,
        salary=salary,
    )


def _validate_employee(employee: Employee) -> list[str]:
    errors: list[str] = []
    if not employee.first_name:
        errors.append("El nombre es obligatorio.")
    if not employee.last_name:
        errors.append("El apellido es obligatorio.")
    if not employee.email:
        errors.append("El correo es obligatorio.")
    return errors


@employee_bp.route("/", methods=["GET"])
def list_employees():
    employees = employee_repository.find_all()
    return render_template("employees/list.html", employees=employees)


@employee_bp.route("/new", methods=["GET"])
def new_employee():
    return render_template("employees/form.html", employee=None, errors=[])


@employee_bp.route("/", methods=["POST"])
def create_employee():
    try:
        employee = _build_employee_from_request()
    except ValueError as exc:
        return render_template("employees/form.html", employee=None, errors=[str(exc)])

    errors = _validate_employee(employee)
    if errors:
        return render_template("employees/form.html", employee=None, errors=errors)

    employee_repository.create(employee)
    return redirect(url_for("employees.list_employees"))


@employee_bp.route("/<int:employee_id>/edit", methods=["GET"])
def edit_employee(employee_id: int):
    employee = employee_repository.find_by_id(employee_id)
    if not employee:
        return redirect(url_for("employees.list_employees"))
    return render_template("employees/form.html", employee=employee, errors=[])


@employee_bp.route("/<int:employee_id>/update", methods=["POST"])
def update_employee(employee_id: int):
    existing = employee_repository.find_by_id(employee_id)
    if not existing:
        return redirect(url_for("employees.list_employees"))

    try:
        employee = _build_employee_from_request(employee_id)
    except ValueError as exc:
        return render_template("employees/form.html", employee=existing, errors=[str(exc)])

    errors = _validate_employee(employee)
    if errors:
        return render_template("employees/form.html", employee=employee, errors=errors)

    employee_repository.update(employee)
    return redirect(url_for("employees.list_employees"))


@employee_bp.route("/<int:employee_id>/delete", methods=["POST"])
def delete_employee(employee_id: int):
    employee_repository.delete(employee_id)
    return redirect(url_for("employees.list_employees"))
