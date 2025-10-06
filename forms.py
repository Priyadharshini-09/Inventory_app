from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, SubmitField
from wtforms.validators import DataRequired

class ProductForm(FlaskForm):
    name = StringField('Product Name', validators=[DataRequired()])
    submit = SubmitField('Save')

class LocationForm(FlaskForm):
    name = StringField('Location Name', validators=[DataRequired()])
    submit = SubmitField('Save')

class MovementForm(FlaskForm):
    product_id = SelectField('Product', coerce=int, validators=[DataRequired()])
    from_location = SelectField('From Location', coerce=int, choices=[(0, 'None')])
    to_location = SelectField('To Location', coerce=int, choices=[(0, 'None')])
    qty = IntegerField('Quantity', validators=[DataRequired()])
    submit = SubmitField('Save')
