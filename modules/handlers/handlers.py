from telethon.custom import Message
from telethon.events import CallbackQuery
from abc import ABC, abstractmethod

from config import Strings
from .buttons import InlineButtonsData, InlineButtons, TextButtons, TextButtonsString, UrlButtons
from ..database import User, Channel, DicePlan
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
        
        match (str(event.message.message)):

            case "/start":
                await client.send_message(event.chat_id, Strings.START_MENU, buttons=TextButtons.START_MENU)

            case TextButtonsString.RULES:
                await client.send_message(entity=event.chat_id, message=Strings.RULES, buttons=TextButtons.START_MENU)

            case TextButtonsString.TRUST:
                await client.send_message(entity=event.chat_id, message=Strings.TRUST, buttons=UrlButtons.trust_channel())

            case TextButtonsString.CONTACT_US:
                await client.send_message(entity=event.chat_id, message=Strings.CONTACT_US, buttons=UrlButtons.CONTACT_US)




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


