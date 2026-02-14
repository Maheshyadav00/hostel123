from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, FloatField, DateField, SubmitField, SelectField
from wtforms.validators import DataRequired

class RoomForm(FlaskForm):
    room_number = StringField('Room Number', validators=[DataRequired()])
    floor = IntegerField('Floor', validators=[DataRequired()])
    capacity = IntegerField('Capacity', validators=[DataRequired()])
    price = FloatField('Price', validators=[DataRequired()])
    submit = SubmitField('Save Room')

class MenuForm(FlaskForm):
    day_of_week = SelectField('Day of Week', choices=[
        ('Monday', 'Monday'), ('Tuesday', 'Tuesday'), ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'), ('Friday', 'Friday'), ('Saturday', 'Saturday'),
        ('Sunday', 'Sunday')
    ], validators=[DataRequired()])
    breakfast = StringField('Breakfast')
    lunch = StringField('Lunch')
    dinner = StringField('Dinner')
    special_items = StringField('Special Items')
    submit = SubmitField('Save Menu')

class StudentAllocationForm(FlaskForm):
    student_email = StringField('Student Email', validators=[DataRequired()])
    room_number = StringField('Room Number', validators=[DataRequired()])
    submit = SubmitField('Allocate Room')
