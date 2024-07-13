from telethon import Button
from typing import List, Tuple
from config import BotConfig
from ..database import Session, Configs, engine

# region TextButton

class TextButtonsString:
    GAME_PANEL = "🎮| بخش بازی |🎮"
    MY_ACCOUNT = "🔐| حساب من |🔐"
    WITHDRAW = "💸| برداشت |💸"
    DEPOSIT_PANEL = "💳|افزایش موجودی|💳"
    RULES = "⚖️|قوانین|⚖️"
    TRUST = "🕵️‍♂️|چطور اعتماد کنم؟|🕵️‍♂️"
    CONTACT_US = "☎️|ارتباط با پشتیبانی|☎️"
    TRON = "🪙|ترون|🪙"
    REFERRAL = "👥|زیر مجموعه گیری|👥"
    BACK_TO_START = "🔙|بازگشت به منو|🔙"

# Button.text(text=TextButtonsString, resize=True, single_use=True)

class TextButtons:
    START_MENU = (
        (
            Button.text(text=TextButtonsString.GAME_PANEL, resize=True, single_use=True),
        ),
        (
            Button.text(text=TextButtonsString.MY_ACCOUNT, resize=True, single_use=True),
            Button.text(text=TextButtonsString.WITHDRAW, resize=True, single_use=True),
        ),
        (
            Button.text(text=TextButtonsString.DEPOSIT_PANEL, resize=True, single_use=True),
        ),
        (
            Button.text(text=TextButtonsString.TRUST, resize=True, single_use=False),
            Button.text(text=TextButtonsString.RULES, resize=True, single_use=True),
        ),
        (
            Button.text(text=TextButtonsString.CONTACT_US, resize=True, single_use=False),
        ),
    )

    DEPOSIT_PLAN = (
        (
            Button.text(text=TextButtonsString.TRON, resize=True, single_use=True),
            Button.text(text=TextButtonsString.REFERRAL, resize=True, single_use=True)
        ),
        (
            Button.text(text=TextButtonsString.BACK_TO_START, resize=True, single_use=True),
        ),
    )

# endregion

# region InlineButton

class InlineButtonsData:
    pass


class InlineButtonString:
    pass


class InlineButtons:
    pass

# endregion

# region UrlButton


class UrlButtonString:
    CONTACT_US = "✍🏻| پیام به ادمین |✍🏻"
    TRUST_CHANNEL = "💰|کانال واریزی ها|💰"


class UrlButtons:
    CONTACT_US = (
        (
            Button.url(text=UrlButtonString.CONTACT_US, url=f"t.me/{BotConfig.SUPPORT_USERNAME}"),
        ),
    )

    @staticmethod
    def trust_channel() -> Tuple[Tuple[Button]]:
        with Session(engine) as session:
            info = session.query(Configs).first()
        
        return (
            (
                Button.url(text=UrlButtonString.TRUST_CHANNEL, url=info.trust_channel_url)
            ),
        )


# endregion
