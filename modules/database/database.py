from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session
from sqlalchemy import String, ForeignKey, create_engine
from typing import List
from config import BotConfig


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)


class User(Base):
    __tablename__ = "users"
    user_id: Mapped[int] = mapped_column(unique=True)
    balance: Mapped[int]
    is_admin: Mapped[bool]
    channels: Mapped[List["Channel"]] = relationship(back_populates="user", cascade="all, delete-orphan")


class Channel(Base):
    __tablename__ = "channels"
    channel_id: Mapped[int] = mapped_column(unique=True)
    channel_name: Mapped[str] = mapped_column(String(300))
    channel_url: Mapped[str] = mapped_column(String(350))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship(back_populates="channels")


class DicePlan(Base):
    __tablename__ = "dice_plans"
    title: Mapped[str] = mapped_column(String(300))
    coefficient: Mapped[int]


engine = create_engine("sqlite:///database.db", echo=False)


def create_table() -> None:
    Base.metadata.create_all(bind=engine)


def defult_data() -> None:

    with Session(bind=engine) as session:

        for admin in BotConfig.DEFULT_ADMINS_USER_ID:
            session.add(User(user_id=admin, is_admin=True))

        plan_1 = DicePlan(title="تاس زوج - ضریب 2", coefficient=2)
        plan_2 = DicePlan(title="تاس فرد - ضریب 2", coefficient=2)

        session.add_all([plan_1, plan_2])
        session.commit()
