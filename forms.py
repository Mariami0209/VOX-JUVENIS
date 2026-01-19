from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class LoginForm(FlaskForm):
    username = StringField("მომხმარებლის სახელი", validators=[DataRequired()])
    password = PasswordField("პაროლი", validators=[DataRequired()])
    submit = SubmitField("შესვლა")


class RegisterForm(FlaskForm):
    username = StringField("მომხმარებლის სახელი", validators=[DataRequired(), Length(min=3)])
    email = StringField("ელ.ფოსტა", validators=[DataRequired(), Email()])
    password = PasswordField("პაროლი", validators=[DataRequired(), Length(min=4)])
    submit = SubmitField("რეგისტრაცია")


class PostForm(FlaskForm):
    title = StringField("სათაური", validators=[DataRequired()])
    content = TextAreaField("შინაარსი", validators=[DataRequired()])
    image_url = StringField("სურათის ლინკი")
    submit = SubmitField("გამოქვეყნება")
