from flask import render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from admin import bp
from models import db, User, Room, Allocation, Menu
from admin.forms import RoomForm, MenuForm, StudentAllocationForm
from functools import wraps

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            abort(403)
        return f(*args, **kwargs)
    return decorated_function

@bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    total_rooms = Room.query.count()
    total_students = User.query.filter_by(role='user').count()
    rooms = Room.query.all()
    available_rooms_count = sum(1 for r in rooms if r.is_available)
    occupied_fully_count = sum(1 for r in rooms if not r.is_available)
    return render_template('admin/dashboard.html', 
                           title='Admin Dashboard',
                           total_rooms=total_rooms, 
                           total_students=total_students,
                           available_rooms=available_rooms_count,
                           occupied_rooms=occupied_fully_count)

@bp.route('/rooms')
@login_required
@admin_required
def rooms():
    rooms = Room.query.all()
    return render_template('admin/rooms.html', title='Manage Rooms', rooms=rooms)

@bp.route('/rooms/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_room():
    form = RoomForm()
    if form.validate_on_submit():
        room = Room(room_number=form.room_number.data,
                    floor=form.floor.data,
                    capacity=form.capacity.data,
                    price=form.price.data)
        db.session.add(room)
        db.session.commit()
        flash('Room added successfully', 'success')
        return redirect(url_for('admin.rooms'))
    return render_template('admin/edit_room.html', form=form, title="Add Room")

@bp.route('/rooms/edit/<int:id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_room(id):
    room = Room.query.get_or_404(id)
    form = RoomForm(obj=room)
    if form.validate_on_submit():
        room.room_number = form.room_number.data
        room.floor = form.floor.data
        room.capacity = form.capacity.data
        room.price = form.price.data
        db.session.commit()
        flash('Room updated successfully', 'success')
        return redirect(url_for('admin.rooms'))
    return render_template('admin/edit_room.html', form=form, title="Edit Room")

@bp.route('/rooms/delete/<int:id>')
@login_required
@admin_required
def delete_room(id):
    room = Room.query.get_or_404(id)
    db.session.delete(room)
    db.session.commit()
    flash('Room deleted', 'success')
    return redirect(url_for('admin.rooms'))

@bp.route('/students')
@login_required
@admin_required
def students():
    students = User.query.filter_by(role='user').all()
    return render_template('admin/students.html', title='Manage Students', students=students)

@bp.route('/students/allocate', methods=['GET', 'POST'])
@login_required
@admin_required
def allocate_student():
    form = StudentAllocationForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.student_email.data).first()
        room = Room.query.filter_by(room_number=form.room_number.data).first()
        
        if not user or user.role != 'user':
            flash('Student found but issue with role or not found', 'error')
            if not user: flash('Student not found', 'error')
            return redirect(url_for('admin.allocate_student'))
        if not room:
            flash('Room not found', 'error')
            return redirect(url_for('admin.allocate_student'))
        if not room.is_available:
            flash('Room not available', 'error')
            return redirect(url_for('admin.allocate_student'))
        
        if user.allocation:
            flash('Student already has a room', 'error')
            return redirect(url_for('admin.allocate_student'))

        allocation = Allocation(user_id=user.id, room_id=room.id)
        db.session.add(allocation)
        db.session.commit()
        flash('Room allocated successfully', 'success')
        return redirect(url_for('admin.students'))
    return render_template('admin/allocate_student.html', form=form, title='Allocate Room')

@bp.route('/students/deallocate/<int:user_id>')
@login_required
@admin_required
def deallocate_student(user_id):
    allocation = Allocation.query.filter_by(user_id=user_id).first()
    if allocation:
        db.session.delete(allocation)
        db.session.commit()
        flash('Student removed from room', 'success')
    return redirect(url_for('admin.students'))

@bp.route('/menu', methods=['GET', 'POST'])
@login_required
@admin_required
def menu():
    menus = Menu.query.all()
    # Sort by day order
    day_order = {
        'Monday': 0, 'Tuesday': 1, 'Wednesday': 2, 'Thursday': 3,
        'Friday': 4, 'Saturday': 5, 'Sunday': 6
    }
    menus.sort(key=lambda x: day_order.get(x.day_of_week, 7))
    return render_template('admin/menu.html', title='Manage Menu', menus=menus)

@bp.route('/menu/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_menu():
    form = MenuForm()
    if form.validate_on_submit():
        # Check if menu for this day already exists
        existing = Menu.query.filter_by(day_of_week=form.day_of_week.data).first()
        if existing:
            flash(f'Menu for {form.day_of_week.data} already exists. Please edit it instead.', 'error')
            return redirect(url_for('admin.menu'))

        menu = Menu(day_of_week=form.day_of_week.data,
                    breakfast=form.breakfast.data,
                    lunch=form.lunch.data,
                    dinner=form.dinner.data,
                    special_items=form.special_items.data)
        db.session.add(menu)
        db.session.commit()
        flash('Menu added successfully', 'success')
        return redirect(url_for('admin.menu'))
    return render_template('admin/edit_menu.html', form=form, title="Add Menu")
