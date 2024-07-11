from telethon.custom import Message
from telethon.events import CallbackQuery
from abc import ABC, abstractmethod

from .buttons import InlineButtonData, InlineButtons, TextButtons, TextButtonsString
from ..database import User, Channel, DicePlan
from .app import client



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
    async def user(event: CallbackQuery.Event) -> None:
        pass


    @staticmethod
    async def admin(event: CallbackQuery.Event) -> None:
        pass


class NewMessageGetInformationsHandlers(HandlerBase):

    @staticmethod
    async def user(event: CallbackQuery.Event) -> None:
        pass


    @staticmethod
    async def admin(event: CallbackQuery.Event) -> None:
        pass


