from flask import render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from ext import db, login_manager
from models import User, Post
from forms import LoginForm, RegisterForm, PostForm
import random

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def init_routes(app):

    @app.route("/")
    def index():
        posts = Post.query.all()
        hero_images = [
            "https://images.unsplash.com/photo-1521737604893-d14cc237f11d",
            "https://images.unsplash.com/photo-1519681393784-d120267933ba",
            "https://images.unsplash.com/photo-1522202176988-66273c2fd55f"
        ]
        return render_template("index.html", posts=posts, hero_images=hero_images)

    @app.route("/login", methods=["GET", "POST"])
    def login():
        form = LoginForm()
        if form.validate_on_submit():
            user = User.query.filter_by(username=form.username.data).first()
            if user and user.password == form.password.data:
                login_user(user)
                return redirect(url_for("index"))
            flash("არასწორი მონაცემები")
        return render_template("login.html", form=form)

    @app.route("/register", methods=["GET", "POST"])
    def register():
        form = RegisterForm()
        if form.validate_on_submit():
            if User.query.filter_by(username=form.username.data).first():
                flash("მომხმარებლის სახელი უკვე გამოყენებულია")
                return redirect(url_for("register"))

            if User.query.filter_by(email=form.email.data).first():
                flash("ეს ელ.ფოსტა უკვე გამოყენებულია")
                return redirect(url_for("register"))

            user = User(
                username=form.username.data,
                email=form.email.data,
                password=form.password.data
            )
            db.session.add(user)
            db.session.commit()
            return redirect(url_for("login"))
        return render_template("register.html", form=form)

    @app.route("/create", methods=["GET", "POST"])
    @login_required
    def create_post():
        form = PostForm()
        if form.validate_on_submit():
            post = Post(
                title=form.title.data,
                content=form.content.data,
                image_url=form.image_url.data,
                author=current_user
            )
            db.session.add(post)
            db.session.commit()
            return redirect(url_for("index"))
        return render_template("create_post.html", form=form)

    @app.route("/ai")
    def ai():
        # მარტივი AI მაგალითი
        messages = [
            ("როგორ ხარ?", "კარგად!"),
            ("რას საქმიანობ?", "ვეხმარები ადამიანებს!"),
            ("რა დროა?", "სწრაფად გიპასუხებ: დროა მოქმედების."),
            ("შენი მიზანი?", "შეხვედრა ხალხის აზრებთან და მხარდაჭერა.")
        ]
        return render_template("ai.html", messages=messages)

    @app.route("/policy")
    def policy():
        return render_template("policy.html")

    @app.route("/logout")
    def logout():
        logout_user()
        return redirect(url_for("index"))
