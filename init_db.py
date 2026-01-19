from app import create_app
from ext import db
from models import User, Post

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    demo_user = User(
        username="giorgi_voice",
        email="giorgi@example.com",
        password="1234"
    )

    demo_post = Post(
        title="ჩემი ხმა — ჩემი ძალა",
        content="მე დავიწყე წერა, რადგან მინდოდა ჩემი აზრი გამეზიარებინა სხვა ახალგაზრდებისთვის. ეს პლატფორმა კი მაძლევს ამის საშუალებას.",
        image_url="https://images.unsplash.com/photo-1500648767791-00dcc994a43e",
        author=demo_user
    )

    db.session.add(demo_user)
    db.session.add(demo_post)
    db.session.commit()

print("ბაზა შექმნილია წარმატებით!")
