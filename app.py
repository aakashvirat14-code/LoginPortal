import hmac
import os
import secrets

from flask import Flask, abort, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get('SECRET_KEY') or secrets.token_hex(32),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE='Lax',
    SESSION_COOKIE_SECURE=os.environ.get('COOKIE_SECURE', '0') == '1',
)

USERNAME = os.environ.get('DEMO_USERNAME', 'admin')
PASSWORD = os.environ.get('DEMO_PASSWORD', 'Admin@123')


def form_token():
    if 'csrf_token' not in session:
        session['csrf_token'] = secrets.token_urlsafe(32)
    return session['csrf_token']


def validate_token():
    expected = session.get('csrf_token', '')
    supplied = request.form.get('csrf_token', '')
    if not expected or not hmac.compare_digest(expected.encode(), supplied.encode()):
        abort(400)


@app.after_request
def prevent_cached_pages(response):
    if request.endpoint in ('login', 'welcome', 'logout'):
        response.headers['Cache-Control'] = 'no-store'
    return response


@app.route('/', methods=['GET', 'POST'])
def login():
    if 'username' in session:
        return redirect(url_for('welcome'))
    error = None
    if request.method == 'POST':
        validate_token()
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        valid_user = hmac.compare_digest(username.encode(), USERNAME.encode())
        valid_password = hmac.compare_digest(password.encode(), PASSWORD.encode())
        if valid_user and valid_password:
            session.clear()
            session['username'] = username
            return redirect(url_for('welcome'))
        error = 'Invalid username or password. Please try again.'
    return render_template('login.html', error=error, csrf_token=form_token())


@app.get('/welcome')
def welcome():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('welcome.html', username=session['username'], csrf_token=form_token())


@app.post('/logout')
def logout():
    validate_token()
    session.clear()
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=int(os.environ.get('PORT', '5000')), debug=False)
