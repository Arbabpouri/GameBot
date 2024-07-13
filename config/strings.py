from modules.database import User, Configs
from .config import BotConfig


class Strings:
    START_MENU = "🔹 سلام به ربات خوش اومدی, از منوی زیر انتخاب کن :"
    ADMIN_PANEL = "💢 به پنل ادمین خوش آمدید"
    CONTACT_US = "💬 تنها جهت پیگیری برداشتتان پیام دهید👇"
    SELECT = "⭕️ یک مورد را انتخاب کنید👇"
    BACKED = "🔙 بازگشتید"
    

    @staticmethod
    def my_account(user: User) -> str:
        return (
            f"🔢 شناسه عددی : <code>{user.user_id}</code>\n\n"
            f"💳 موجودی شما : {user.balance:,} تومان\n\n"
            "👥 تعداد زیر مجموعه های شما : {}"
        )
    
    @staticmethod
    def referral_banner(user_id: int, referral_info: Configs) -> str:
        return (
            "⚠️ با تاس🎲 انداختن پول در بیار!\n\n"

            "ربات زیر با تاس🎲 انداختن پول میده باورت میشه؟ :)\n\n"

            f"🎁 به کاربرای جدید هم {referral_info.entry_prize:,} تومان هدیه خوش آمدگویی میده از دستش نده 🥳👇\n\n"

            f"https://t.me/{BotConfig.BOT_USERNAME}/?start={user_id}"
        )
    
    @staticmethod
    def referral_reply(user: User, referral_info: Configs) -> str:
        return (
            f"⚠️ بنر بالا را برای دوستانتان ارسال کنید و به ازای هر شخصی که با لینک شما در ربات عضو شود {referral_info.referral_bonus:,} تومان اعتبار هدیه دریافت خواهید کرد.\n\n"

            "👥 تعداد زیرمجموعه شما: {}"
        )
    