from app import create_app, db
from models import User, Room, Menu
import os

app = create_app()

basedir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(basedir, 'hostel_new.db')
if os.path.exists(db_path):
    try:
        os.remove(db_path)
        print("Existing database deleted.")
    except PermissionError:
        print("Could not delete database file (it might be locked). Continuing with create_all...")

with app.app_context():
    print("Creating database tables...")
    db.create_all()
    
    # Check if admin exists
    admin = User.query.filter_by(email='admin@hostel.com').first()
    if not admin:
        admin = User(name='Admin', email='admin@hostel.com', role='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("Admin user created: admin@hostel.com / admin123")
    else:
        print("Admin user already exists.")

    # Add some dummy rooms if none exist
    if Room.query.count() == 0:
        db.session.add(Room(room_number='101', floor=1, capacity=3, price=5000))
        db.session.add(Room(room_number='102', floor=1, capacity=3, price=5000))
        db.session.add(Room(room_number='201', floor=2, capacity=2, price=6000))
        db.session.add(Room(room_number='305', floor=3, capacity=1, price=8000))
        db.session.commit()
        print("Dummy rooms created.")
    
    # Add Fixed Weekly Menu
    if Menu.query.count() == 0:
        menus = [
            Menu(day_of_week='Monday', breakfast='Pancakes', lunch='Grilled Chicken', dinner='Pasta', special_items='Ice Cream'),
            Menu(day_of_week='Tuesday', breakfast='Oatmeal', lunch='Tacos', dinner='Steak', special_items='Brownie'),
            Menu(day_of_week='Wednesday', breakfast='Eggs & Toast', lunch='Burger', dinner='Soup & Salad', special_items='Cheesecake'),
            Menu(day_of_week='Thursday', breakfast='Waffles', lunch='Sandwich', dinner='Pizza', special_items='Donut'),
            Menu(day_of_week='Friday', breakfast='Bagel', lunch='Fish & Chips', dinner='Curry', special_items='Pudding'),
            Menu(day_of_week='Saturday', breakfast='Cereal', lunch='Hot Dog', dinner='BBQ Ribs', special_items='Soda'),
            Menu(day_of_week='Sunday', breakfast='French Toast', lunch='Roast Beef', dinner='Stir Fry', special_items='Pie')
        ]
        db.session.bulk_save_objects(menus)
        db.session.commit()
        print("Weekly menu created.")

    print("Setup complete.")
