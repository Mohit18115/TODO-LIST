from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app import db
from app.models import Task

tasks_bp = Blueprint('tasks', __name__)

# View all tasks
@tasks_bp.route('/')
def view_tasks():
    if 'user' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('auth.login'))

    tasks = Task.query.all()
    return render_template('tasks.html', tasks=tasks)

# Add a new task
@tasks_bp.route('/add', methods=['POST'])
def add_tasks():
    if 'user' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('auth.login'))

    title = request.form.get('title')
    if title:
        new_task = Task(title=title)
        db.session.add(new_task)
        db.session.commit()
        flash('Task added successfully', 'success')
    return redirect(url_for('tasks.view_tasks'))

# Toggle task status
@tasks_bp.route('/toggle/<int:task_id>', methods=['POST'])
def toggle_status(task_id):
    if 'user' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('auth.login'))

    task = Task.query.get_or_404(task_id)
    task.status = 'Completed' if task.status == 'Pending' else 'Pending'
    db.session.commit()
    return redirect(url_for('tasks.view_tasks'))

# Clear all tasks
@tasks_bp.route('/clear', methods=['POST'])
def clear_tasks():
    if 'user' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('auth.login'))

    Task.query.delete()
    db.session.commit()
    flash('All tasks cleared', 'success')
    return redirect(url_for('tasks.view_tasks'))
