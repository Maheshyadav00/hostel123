from flask import Flask, redirect, url_for
from config import Config
from models import db, User
from flask_login import LoginManager

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    from auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from admin import bp as admin_bp
    app.register_blueprint(admin_bp, url_prefix='/admin')

    from user import bp as user_bp
    app.register_blueprint(user_bp, url_prefix='/user')

    @app.route('/')
    def index():
        return redirect(url_for('auth.login'))

    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
