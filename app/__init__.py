from flask import Flask

from app.application.service import MahasiswaService
from app.infrastructure.database import SqlMahasiswaRepository
from app.presentation.api import create_api
from app.presentation.web import create_web


def create_app(database_url=None):
    app = Flask(__name__, template_folder="presentation/templates")
    service = MahasiswaService(SqlMahasiswaRepository(database_url))
    app.register_blueprint(create_web(service))
    app.register_blueprint(create_api(service))
    return app
