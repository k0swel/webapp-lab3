from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user

app = Flask(__name__, template_folder='frontend', static_folder='frontend')
app.secret_key = 'k0swel-3lab-secret-key-2024'

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login_page'
login_manager.login_message = 'Для доступа к запрашиваемой странице необходимо пройти процедуру аутентификации.'
login_manager.login_message_category = 'warning'


class User(UserMixin):
    def __init__(self, id, username, password):
        self.id = id
        self.username = username
        self.password = password


users = {
    1: User(1, 'user', 'qwerty')
}


@login_manager.user_loader
def load_user(user_id):
    return users.get(int(user_id))


@app.route('/')
def index():
    return render_template('index/index.html')


@app.route('/counter')
def counter_page():
    session['visit_count'] = session.get('visit_count', 0) + 1
    return render_template('counter/counter.html', count=session['visit_count'])


@app.route('/login', methods=['GET', 'POST'])
def login_page():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        remember = bool(request.form.get('remember'))

        user = next(
            (u for u in users.values() if u.username == username and u.password == password),
            None
        )

        if user:
            login_user(user, remember=remember)
            flash('Вы успешно вошли в систему!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('index'))
        else:
            flash('Неверный логин или пароль. Попробуйте ещё раз.', 'danger')

    return render_template('login/login.html')


@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('index'))


@app.route('/secret')
@login_required
def secret_page():
    return render_template('secret/secret.html')


if __name__ == '__main__':
    app.run(port=80)
