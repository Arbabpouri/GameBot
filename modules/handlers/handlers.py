from telethon.custom import Message
from telethon.events import CallbackQuery
from telethon.types import Channel as ChannelInstance, PeerChannel
from telethon.tl.functions.channels import GetFullChannelRequest
from abc import ABC, abstractmethod

from config import Strings, BotConfig
from .buttons import InlineButtonsData, InlineButtons, TextButtons, TextButtonsString, UrlButtons
from ..database import User, Channel, DicePlan, Session, engine, Configs
from .app import client
from .step import Step, step_limit, BasePermission


# function for add new users if not database
def add_user(user_id: int):
    with Session(engine) as session:

        user = session.query(User).filter_by(user_id=int(user_id)).first()

        if not user:
            user = User(user_id=int(user_id))
            session.add(user)
            session.commit()


# del user from step
def del_step(user_id: int) -> None:
    if int(user_id) in step_limit:
        del step_limit[int(user_id)]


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
        data = event.data.decode()

        match(data):

            case InlineButtonsData.BACK_TO_ADMIN:
                await event.edit(Strings.BACKED, buttons=InlineButtons.ADMIN_PANEL)

            case InlineButtonsData.BOT_STATS:
                with Session(engine) as session:
                    users = session.query(User).count()
                    channels = session.query(Channel).count()
                
                await event.answer(Strings.bot_stats(users, channels), alert=True)

            case InlineButtonsData.ADMIN_SETTING_PANEL:
                await event.edit(Strings.SELECT, buttons=InlineButtons.ADMIN_SETTING)

            case InlineButtonsData.USER_SETTING_PANEL:
                await event.edit(Strings.SELECT, buttons=InlineButtons.USER_SETTING)

            case InlineButtonsData.CHANNEL_PANEL:
                with Session(engine) as session:
                    channels = session.query(Channel).all()
                await event.edit(Strings.SELECT, buttons=InlineButtons.channels_panel(channels))

            case InlineButtonsData.SEND_PANEL:
                await event.edit(Strings.SELECT, buttons=InlineButtons.SEND_PANEL)

            case InlineButtonsData.CHANGE_CONFIGS:
                await event.edit(Strings.SELECT, buttons=InlineButtons.CONFIGS_PANEL)

            case InlineButtonsData.ADD_ADMIN | InlineButtonsData.DELETE_ADMIN:
                step = BasePermission(PART=Step.ADD_ADMIN if data == InlineButtonsData.ADD_ADMIN else Step.DELETE_ADMIN)
                step_limit[int(event.sender_id)] = step
                await event.edit(Strings.ENTER_USER_ID)

            case InlineButtonsData.SHOW_ADMINS:
                with Session(engine) as session:
                    admins = session.query(User).filter_by(is_admin=True).all()
                await event.edit(Strings.show_admins(admins), buttons=InlineButtons.ADMIN_SETTING, parse_mode='html')

            case InlineButtonsData.ADD_CHANNEL:
                step = BasePermission(PART=Step.ADD_CHANNEL)
                step_limit[int(event.sender_id)] = step
                await event.edit(Strings.ADD_CHANNEL)

            case data if (str(data).startswith(InlineButtonsData.DELETE_CHANNEL)):
                channel_id = str(data).replace(InlineButtonsData.DELETE_CHANNEL, '')
                with Session(engine) as session:
                    channel = session.query(Channel).filter_by(channel_id=int(channel_id)).first()

                    if channel:
                        session.delete(channel)
                        session.commit()
                        channels = session.query(Channel).all()
                        await event.edit(Strings.DELETED, InlineButtons.channels_panel(channels))

            case InlineButtonsData.BAN_USER | InlineButtonsData.UNBAN_USER:
                step = BasePermission(PART=Step.BAN_USER if data == InlineButtonsData.BAN_USER else Step.UNBAN_USER)
                step_limit[int(event.sender_id)] = step
                await event.edit(Strings.ENTER_USER_ID)

            case InlineButtonsData.SHOW_USER_INFO:
                await event.answer(Strings.NEW_UPDATE)

            case InlineButtonsData.CHANGE_ENTERY_PRIZE:
                step = BasePermission(PART=Step.CHANGE_ENTERY_PRIZE)
                step_limit[int(event.sender_id)] = step
                await event.edit(Strings.ENTER_VALUE)

            case InlineButtonsData.CHANGE_REFERRAL_BONUS:
                step = BasePermission(PART=Step.CHANGE_REFERRAL_BONUS)
                step_limit[int(event.sender_id)] = step
                await event.edit(Strings.ENTER_VALUE)

            case InlineButtonsData.CHANGE_HELP_TEXT:
                step = BasePermission(PART=Step.CHANGE_HELP_TEXT)
                step_limit[int(event.sender_id)] = step
                await event.edit(Strings.ENTER_TEXT)

            case InlineButtonsData.CHANGE_RULES_TEXT:
                step = BasePermission(PART=Step.CHANGE_RULES_TEXT)
                step_limit[int(event.sender_id)] = step
                await event.edit(Strings.ENTER_TEXT)

            case InlineButtonsData.CHANGE_TRUST_CHANNEL:
                step = BasePermission(PART=Step.CHANGE_TRUST_CHANNEL)
                step_limit[int(event.sender_id)] = step
                await event.edit(Strings.ENTER_URL)


class NewMessageHandlers(HandlerBase):

    @staticmethod
    async def user(event: Message) -> None:

        add_user(int(event.sender_id))
        
        match (str(event.message.message)):

            case "/start":
                del_step(event.sender_id)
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
        
        match (str(event.message.message)):
            case "/admin" | "/panel":
                await client.send_message(entity=event.chat_id, message=Strings.ADMIN_PANEL, buttons=InlineButtons.ADMIN_PANEL)


class NewMessageGetInformationsHandlers(HandlerBase):

    @staticmethod
    async def user(event: Message) -> None:
        pass


    @staticmethod
    async def admin(event: Message) -> None:
        
        info = step_limit.get(int(event.sender_id))
        if not info:
            return
        
        match(info.PART):

            case Step.ADD_ADMIN | Step.DELETE_ADMIN:
                user_id = str(event.message.message)

                if user_id == str(event.sender_id):
                    await event.reply(Strings.NO_YOU)

                elif user_id == str(BotConfig.CREATOR_USER_ID):
                    await event.reply(Strings.IS_CREATOR)

                elif user_id.isnumeric():

                    with Session(engine) as session:
                        user = session.query(User).filter_by(user_id=int(user_id)).first()

                        if user:

                            if user.is_admin:

                                if info.PART == Step.ADD_ADMIN:
                                    await event.reply(Strings.USER_EXIST)
                                else:
                                    user.is_admin = False
                                    session.commit()
                                    await event.reply(Strings.DELETED, buttons=InlineButtons.ADMIN_SETTING)
                                    del_step(event.sender_id)
                            else:

                                if info.PART == Step.ADD_ADMIN:
                                    user.is_admin = True
                                    session.commit()
                                    await event.reply(Strings.ADDED, buttons=InlineButtons.ADMIN_SETTING)
                                    del_step(event.sender_id)
                                else:
                                    await event.reply(Strings.USER_NOT_EXIST)

                        else:
                            await event.reply(Strings.PLEASE_START_BOT)
                else:

                    await event.reply(Strings.ENTER_NUMBER)

            case Step.ADD_CHANNEL:
                if event.forward and (isinstance((channel := await event.forward.get_chat()), ChannelInstance)):
                    try:
                        if channel.admin_rights:
                            with Session(engine) as session:
                                channel = session.query(Channel).filter_by(channel_id=channel.id).first()
                                
                                try:

                                    if not channel:
                                        channel_info = await client(GetFullChannelRequest(PeerChannel(int(channel.id))))
                                        channel = Channel(channel_id=int(channel.id), channel_name=channel.title, channel_url=channel_info.full_chat.exported_invite.link)
                                        session.add(channel)
                                        session.commit()
                                    
                                    await event.reply(Strings.ADDED, buttons=InlineButtons.ADMIN_PANEL)

                                except Exception as e:
                                    await event.edit(Strings.BOT_NOT_ADMIN)

                        else:
                            await event.reply(Strings.BOT_NOT_ADMIN)
                    except Exception as e:
                        print(e)
                        await event.reply(Strings.ERROR, buttons=InlineButtons.ADMIN_PANEL)
                        del_step(event.sender_id)

            case Step.BAN_USER | Step.UNBAN_USER:
                pass

            case Step.SHOW_USER_INFO:
                pass

            case Step.CHANGE_ENTERY_PRIZE:
                pass

            case Step.CHANGE_REFERRAL_BONUS:
                pass

            case Step.CHANGE_HELP_TEXT:
                pass

            case Step.CHANGE_RULES_TEXT:
                pass

            case Step.CHANGE_TRUST_CHANNEL:
                pass






