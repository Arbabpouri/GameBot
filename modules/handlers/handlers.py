from telethon.custom import Message
from telethon.events import CallbackQuery
from abc import ABC, abstractmethod

from config import Strings, BotConfig
from .buttons import InlineButtonsData, InlineButtons, TextButtons, TextButtonsString, UrlButtons
from ..database import User, Channel, DicePlan, Session, engine, Configs
from .app import client


def add_user(user_id: int) -> None:
    pass


class HandlerBase(ABC):

    @abstractmethod
    async def user(event) -> None:
        pass


    @abstractmethod
    async def admin(event) -> None:
        pass


class CallBackQueryHandlers(HandlerBase):

    @staticmethod
    async def user(event: CallbackQuery.Event) -> None:
        pass


    @staticmethod
    async def admin(event: CallbackQuery.Event) -> None:
        pass


class NewMessageHandlers(HandlerBase):

    @staticmethod
    async def user(event: Message) -> None:

        add_user(int(event.sender_id))
        
        match (str(event.message.message)):

            case "/start":
                await client.send_message(event.chat_id, Strings.START_MENU, buttons=TextButtons.START_MENU)

            case TextButtonsString.RULES:
                with Session(engine) as session:
                    config = session.query(Configs).first()
                await client.send_message(entity=event.chat_id, message=config.rules_text, buttons=TextButtons.START_MENU)

            case TextButtonsString.TRUST:
                with Session(engine) as session:
                    config = session.query(Configs).first()
                await client.send_message(entity=event.chat_id, message=config.trust_text, buttons=UrlButtons.trust_channel(), parse_mode="html")

            case TextButtonsString.CONTACT_US:
                await client.send_message(entity=event.chat_id, message=Strings.CONTACT_US, buttons=UrlButtons.CONTACT_US)

            case TextButtonsString.MY_ACCOUNT:
                with Session(engine) as session:
                    user = session.query(User).filter_by(user_id=int(event.sender_id)).first()
                await client.send_message(entity=event.chat_id, message=Strings.my_account(user), buttons=TextButtons.START_MENU, parse_mode='html')

            case TextButtonsString.DEPOSIT_PANEL:
                await client.send_message(entity=event.chat_id, message=Strings.SELECT, buttons=TextButtons.DEPOSIT_PLAN)

            case TextButtonsString.TRON:
                pass

            case TextButtonsString.REFERRAL:
                with Session(engine) as session:

                    user = session.query(User).filter_by(user_id=int(event.sender_id)).first()
                    configs = session.query(Configs).first()

                message = await client.send_file(entity=event.chat_id, file=BotConfig.REFERRAL_IMAGE_ADDRESS, caption=Strings.referral_banner(event.sender_id, configs))
                await client.send_message(entity=event.chat_id, message=Strings.referral_reply(user, configs), buttons=TextButtons.DEPOSIT_PLAN, reply_to=message)

            case TextButtonsString.BACK_TO_START:
                await client.send_message(entity=event.chat_id, message=Strings.BACKED, buttons=TextButtons.START_MENU)



    @staticmethod
    async def admin(event: Message) -> None:
        pass


class NewMessageGetInformationsHandlers(HandlerBase):

    @staticmethod
    async def user(event: CallbackQuery.Event) -> None:
        pass


    @staticmethod
    async def admin(event: CallbackQuery.Event) -> None:
        pass


