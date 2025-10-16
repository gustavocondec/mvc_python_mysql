import os


class Config:
    """Centraliza la configuración de la aplicación y la conexión a MySQL."""

    MYSQL_HOST = os.environ.get("MYSQL_HOST", "localhost")
    MYSQL_PORT = int(os.environ.get("MYSQL_PORT", "3306"))
    MYSQL_DATABASE = os.environ.get("MYSQL_DATABASE", "empleados_db")
    MYSQL_USER = os.environ.get("MYSQL_USER", "root")
    MYSQL_PASSWORD = os.environ.get("MYSQL_PASSWORD", "")
    MYSQL_POOL_NAME = os.environ.get("MYSQL_POOL_NAME", "empleados_pool")
    MYSQL_POOL_SIZE = int(os.environ.get("MYSQL_POOL_SIZE", "5"))
