from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session
from sqlalchemy import String, ForeignKey, create_engine, Integer, Text
from typing import List
from config import BotConfig


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)


class User(Base):
    __tablename__ = "users"
    user_id: Mapped[int] = mapped_column(unique=True)
    balance: Mapped[int] = mapped_column(Integer, default=0)
    is_admin: Mapped[bool]
    channels: Mapped[List["Channel"]] = relationship(back_populates="user", cascade="all, delete-orphan")


class Referral(Base):
    __tablename__ = "referrals"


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


class Configs(Base):
    __tablename__ = "configs"
    trust_channel_url: Mapped[str] = mapped_column(String(300), default=BotConfig.DEFULT_TRUST_CHANNEL_URL)
    trust_text: Mapped[str] = mapped_column(Text(1000), default=BotConfig.DEFULT_TRUST_TEXT)
    rules_text: Mapped[str] = mapped_column(Text(1000), default=BotConfig.DEFULT_RULES_TEXT)
    entry_prize: Mapped[int] = mapped_column(Integer, default=BotConfig.DEFULT_ENTRY_PRIZE)
    referral_bonus: Mapped[int] = mapped_column(Integer, default=BotConfig.DEFULT_REFERRAL_BONUS)



engine = create_engine("sqlite:///database.db", echo=False)


def create_table() -> None:
    Base.metadata.create_all(bind=engine)


def defult_data() -> None:

    with Session(bind=engine) as session:

        for admin in BotConfig.DEFULT_ADMINS_USER_ID:
            session.add(User(user_id=admin, is_admin=True))

        plan_1 = DicePlan(title="تاس زوج - ضریب 2", coefficient=2)
        plan_2 = DicePlan(title="تاس فرد - ضریب 2", coefficient=2)
        configs = Configs()

        session.add_all([plan_1, plan_2, configs])
        session.commit()
