import os
from flask import Flask, jsonify
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate

from config import config
from models import db, bcrypt, User, Note
from routes import auth_bp, notes_bp


migrate = Migrate()
jwt = JWTManager()


def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'default')

    app = Flask(__name__)
    app.config.from_object(config[config_name])

    db.init_app(app)
    bcrypt.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(notes_bp)

    @app.route('/')
    def index():
        return jsonify({
            'message': 'Productivity API',
            'version': '1.0.0',
            'endpoints': {
                'auth': {
                    'signup': 'POST /auth/signup',
                    'login': 'POST /auth/login',
                    'logout': 'DELETE /auth/logout',
                    'me': 'GET /auth/me',
                    'refresh': 'POST /auth/refresh'
                },
                'notes': {
                    'list': 'GET /notes',
                    'get': 'GET /notes/<id>',
                    'create': 'POST /notes',
                    'update': 'PATCH /notes/<id>',
                    'delete': 'DELETE /notes/<id>',
                    'stats': 'GET /notes/stats'
                }
            }
        })

    @app.route('/health')
    def health():
        return jsonify({'status': 'healthy'}), 200

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Resource not found'}), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return jsonify({'error': 'Internal server error'}), 500

    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({'error': 'Token has expired'}), 401

    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return jsonify({'error': 'Invalid token'}), 401

    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return jsonify({'error': 'Authorization required'}), 401

    return app


app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)