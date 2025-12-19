from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    IntegerField,
    DecimalField,
    SelectField,
    TextAreaField,
    PasswordField,
    SubmitField,
)
from wtforms.validators import DataRequired, Optional, NumberRange
from flask_wtf.file import FileField, FileAllowed


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")


class CategoryForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    description = TextAreaField("Description", validators=[Optional()])
    submit = SubmitField("Save")


class ProductForm(FlaskForm):
    sku = StringField("SKU", validators=[DataRequired()])
    name = StringField("Name", validators=[DataRequired()])
    description = TextAreaField("Description", validators=[Optional()])
    category_id = SelectField("Category", coerce=int, validators=[Optional()])
    cost_price = DecimalField("Cost Price", validators=[Optional()], places=2)
    selling_price = DecimalField(
        "Selling Price", validators=[Optional()], places=2)
    quantity = IntegerField(
        "Quantity", validators=[Optional(), NumberRange(min=0)]
    )
    reorder_level = IntegerField(
        "Reorder Level", validators=[Optional(), NumberRange(min=0)]
    )
    submit = SubmitField("Save")


class StockAdjustForm(FlaskForm):
    delta = IntegerField("Delta (use negative for out)",
                         validators=[DataRequired()])
    reference = StringField("Reference", validators=[Optional()])
    remarks = TextAreaField("Remarks", validators=[Optional()])
    submit = SubmitField("Adjust")


class CSVImportForm(FlaskForm):
    csv_file = FileField('CSV File', validators=[
        DataRequired(),
        FileAllowed(['csv'], 'CSV files only!')
    ])
    submit = SubmitField('Import')
