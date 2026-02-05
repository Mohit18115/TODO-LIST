from flask import Blueprint, render_template, request, redirect, url_for, flash, session

auth_bp = Blueprint('auth', __name__)  # 'auth' is the blueprint name!

USER_CREDENTIALS = {
    'admin': '1234'
}

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if USER_CREDENTIALS.get(username) == password:
            session['user'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('tasks.view_tasks'))
        else:
            flash('Invalid credentials', 'error')
    return render_template('login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username in USER_CREDENTIALS:
            flash('Username already exists!', 'error')
            return redirect(url_for('auth.register'))
        USER_CREDENTIALS[username] = password
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('auth.login'))  # Must be 'auth.login'
    return render_template('register.html')


@auth_bp.route('/logout')
def logout():
    session.pop('user', None)
    flash('Logged out', 'info')
    return redirect(url_for('auth.login'))
