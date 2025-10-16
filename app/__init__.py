from flask import Flask

from app.controllers.employee_controller import employee_bp


def create_app():
    """Application factory that wires configuration, database, and blueprints."""
    app = Flask(__name__, template_folder="../templates")
    app.config.from_object("app.config.Config")

    # Register blueprints (controllers)
    app.register_blueprint(employee_bp, url_prefix="/employees")

    @app.route("/")
    def index():
        return {"message": "Servicio de empleados operativo. Visita /employees."}

    return app
