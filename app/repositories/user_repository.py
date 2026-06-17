from app.models.user import User


def get_all_users(db):
    return db.query(User).all()


def get_user_by_id(db, user_id):
    return (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )


def get_user_by_email(db, email):
    return (
        db.query(User)
        .filter(User.email == email)
        .first()
    )


def create_user(db, name, email, password, role="user"):
    user = User(
        name=name,
        email=email,
        password=password,
        role=role
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def update_user(db, user):
    db.commit()
    db.refresh(user)

    return user
