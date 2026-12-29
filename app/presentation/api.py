from dataclasses import asdict

from flask import Blueprint, jsonify, request

from app.domain.mahasiswa import DuplicateNimError, NotFoundError, ValidationError


def create_api(service):
    api = Blueprint("api", __name__, url_prefix="/api/mahasiswa")

    def body():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            raise ValidationError("Body harus JSON object (Content-Type: application/json)")
        return data

    @api.get("")
    def daftar():
        return jsonify([asdict(m) for m in service.daftar()])

    @api.get("/<int:id>")
    def detail(id):
        return jsonify(asdict(service.ambil(id)))

    @api.post("")
    def tambah():
        return jsonify(asdict(service.tambah(body()))), 201

    @api.put("/<int:id>")
    def ubah(id):
        return jsonify(asdict(service.ubah(id, body())))

    @api.delete("/<int:id>")
    def hapus(id):
        service.hapus(id)
        return jsonify(message="Data dihapus")

    for error, kode in ((ValidationError, 400), (NotFoundError, 404), (DuplicateNimError, 409)):
        api.register_error_handler(error, lambda e, kode=kode: (jsonify(error=str(e)), kode))
    return api
