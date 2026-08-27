from db.database import SessionLocal
from models import User
from core.security import hash_password


def create_admin():
    db = SessionLocal()

    admin = User(
        email="admin@gmail.com",
        password_hash=hash_password("123456"),
        full_name="Admin",
        role="ADMIN"
    )

    db.add(admin)
    db.commit()
    db.refresh(admin)

    print("Đã tạo tài khoản ADMIN")

    db.close()


if __name__ == "__main__":
    create_admin()