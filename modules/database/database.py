from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session
from sqlalchemy import String, ForeignKey, create_engine, Integer, Text
from typing import List
from config import BotConfig


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)


class User(Base):
    __tablename__ = "users"
    user_id: Mapped[int] = mapped_column(unique=True)
    balance: Mapped[int] = mapped_column(default=BotConfig.DEFULT_ENTRY_PRIZE)
    is_admin: Mapped[bool] = mapped_column(default=False)
    is_ban: Mapped[bool] = mapped_column(default=False)
    referrals: Mapped[List["Referral"]] = relationship(back_populates="invited_by_user", cascade="all, delete-orphan", foreign_keys="Referral.invited_by_user_id")
    invited_by: Mapped["Referral"] = relationship(back_populates="invited_user", uselist=False, foreign_keys="Referral.invited_user_id")


class Referral(Base):
    __tablename__ = "referrals"
    invited_by_user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    invited_by_user: Mapped["User"] = relationship(back_populates="referrals", foreign_keys=[invited_by_user_id])
    
    invited_user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), unique=True)
    invited_user: Mapped["User"] = relationship(back_populates="invited_by", foreign_keys=[invited_user_id])

    is_active: Mapped[bool] = mapped_column(default=False)


class Channel(Base):
    __tablename__ = "channels"
    channel_id: Mapped[int] = mapped_column(unique=True)
    channel_name: Mapped[str] = mapped_column(String(300))
    channel_url: Mapped[str] = mapped_column(String(350))


class DicePlan(Base):
    __tablename__ = "dice_plans"
    title: Mapped[str] = mapped_column(String(300))
    coefficient: Mapped[int]


class Configs(Base):
    __tablename__ = "configs"
    trust_channel_url: Mapped[str] = mapped_column(String(300), default=BotConfig.DEFULT_TRUST_CHANNEL_URL)
    trust_text: Mapped[str] = mapped_column(Text(BotConfig.TEXT_LONG), default=BotConfig.DEFULT_TRUST_TEXT)
    rules_text: Mapped[str] = mapped_column(Text(BotConfig.TEXT_LONG), default=BotConfig.DEFULT_RULES_TEXT)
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
