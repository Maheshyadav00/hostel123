from flask import render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from user import bp
from models import Room, Menu, Allocation
from datetime import datetime

@bp.route('/dashboard')
@login_required
def dashboard():
    allocation = Allocation.query.filter_by(user_id=current_user.id).first()
    room = None
    if allocation:
        room = Room.query.get(allocation.room_id)
    
    today_day = datetime.now().strftime('%A')
    today_menu = Menu.query.filter_by(day_of_week=today_day).first()
    
    return render_template('user/dashboard.html', 
                           title='Dashboard',
                           room=room,
                           menu=today_menu)

@bp.route('/rooms')
@login_required
def rooms():
    rooms = Room.query.all()
    available_rooms = [r for r in rooms if r.is_available]
    return render_template('user/rooms.html', title='Available Rooms', rooms=available_rooms)

@bp.route('/menu')
@login_required
def menu():
    menus = Menu.query.all()
    day_order = {
        'Monday': 0, 'Tuesday': 1, 'Wednesday': 2, 'Thursday': 3,
        'Friday': 4, 'Saturday': 5, 'Sunday': 6
    }
    menus.sort(key=lambda x: day_order.get(x.day_of_week, 7))
    return render_template('user/menu.html', title='Hostel Menu', menus=menus)
