🌐 **English** · [فارسی](README.fa.md)

# GameBot

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telethon-1.36.0-26A5E4?logo=telegram&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.34-D71F00?logo=sqlalchemy&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-2.9.0-E92063?logo=pydantic&logoColor=white)

A Persian-language Telegram bot for online dice gaming, referral rewards, TRON deposits, and withdrawals, backed by SQLite and an inline admin panel.

## Features

- **Dice Game (`🎲|بازی تاس|🎲`)**: Play using Telegram's native animated dice (`InputMediaDice`) with configurable betting plans:
  - Exact number match (`1`–`6`) at **6×** multiplier
  - Even / Odd match at **2×** multiplier
- **User Account & Wallet (`🔐| حساب من |🔐`)**: Automatic registration with a configurable welcome bonus (`DEFULT_ENTRY_PRIZE`), balance tracking, and referral statistics.
- **TRON Deposits (`💳|افزایش موجودی|💳`)**: Users submit deposit amounts and receipts to a configured TRON wallet (`WALLET`), with inline admin approval/rejection logged to `PAYMNET_CHANNEL`.
- **Withdrawals (`💸| برداشت |💸`)**: Users request payouts with a unique UUID `withdraw_code` and destination wallet; admins review and log TXIDs to `WITHDRAW_CHANNEL` and `WITHDRAW_CHANNEL_LOG`.
- **Referral System (`👥|زیر مجموعه گیری|👥`)**: Deep-link invitations (`/start <user_id>`) with a promotional banner (`bot/images/referral.png`) and automatic referral bonus once the invited user passes forced channel verification.
- **Forced Channel Join**: Verifies membership across all channels stored in the `channels` table before allowing bot usage or activating referrals.
- **Info & Support**: Dedicated sections for bot rules (`⚖️|قوانین|⚖️`), trust information (`🕵️‍♂️|چطور اعتماد کنم؟|🕵️‍♂️`), and direct support contact (`☎️|ارتباط با پشتیبانی|☎️`).
- **Inline Admin Panel (`/admin` or `/panel`)**:
  - View bot statistics
  - Add, remove, and list admins
  - Ban, unban, and inspect user profiles
  - Add and remove forced-join channels
  - Send direct messages to a user or broadcast to all users
  - Update rules text, help/trust text, entry prize, trust channel URL, and referral bonus live in the database

## Tech Stack

- **Language**: Python 3
- **Telegram Client**: [Telethon](https://github.com/LonamiWebs/Telethon) (`1.36.0`)
- **Database & ORM**: SQLite + [SQLAlchemy](https://www.sqlalchemy.org/) (`2.0.34`)
- **State & Validation**: [Pydantic](https://docs.pydantic.dev/) (`2.9.0`)

## Project Structure

```text
GameBot/
├── requirements.txt
├── README.md
├── README.fa.md
└── bot/
    ├── main.py                  # Entry point & CLI commands (create-table, defult-data, run)
    ├── config/
    │   ├── config.py            # BotConfig class (API credentials, channels, wallet, defaults)
    │   └── strings.py           # Persian message templates & UI strings
    ├── images/
    │   └── referral.png         # Referral banner image
    └── modules/
        ├── enums.py
        ├── database/
        │   └── database.py      # SQLAlchemy models (User, Withdraw, Channel, DicePlan, Configs)
        └── handlers/
            ├── app.py           # Telethon client initialization
            ├── buttons.py       # Reply & inline keyboard layouts
            ├── handlers.py      # Message, callback, game, deposit, withdraw & admin handlers
            ├── rules.py         # Event filter predicates
            └── step.py          # Multi-step conversation state (Step, Permission)
```

## Getting Started

### Prerequisites

- Python 3.10 or higher
- A Telegram Bot Token from [@BotFather](https://t.me/BotFather) and Telegram API credentials (`API_ID`, `API_HASH`) from [my.telegram.org](https://my.telegram.org)

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/Arbabpouri/GameBot.git
   cd GameBot
   ```

2. **Create a virtual environment and install dependencies**

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Configure the bot**

   Edit `bot/config/config.py` and set your credentials, admin IDs, channel IDs, and wallet address inside `BotConfig`.

4. **Initialize the database**

   Run the following commands from inside the `bot/` directory:

   ```bash
   cd bot
   python main.py create-table
   python main.py defult-data
   ```

## Configuration

All settings are defined in `BotConfig` inside [`bot/config/config.py`](bot/config/config.py):

| Key | Description |
| :--- | :--- |
| `SESSION_NAME` | Telethon session filename (default: `"bot"`) |
| `API_ID` | Telegram API ID |
| `API_HASH` | Telegram API Hash |
| `BOT_TOKEN` | Telegram Bot Token |
| `BOT_USERNAME` | Bot username without `@` |
| `DEFULT_ADMINS_USER_ID` | Set of initial admin Telegram user IDs |
| `CREATOR_USER_ID` | Owner Telegram user ID for system alerts |
| `SUPPORT_USERNAME` | Support Telegram username without `@` |
| `REFERRAL_IMAGE_ADDRESS` | Path to the referral banner (`./images/referral.png`) |
| `DEFULT_TRUST_CHANNEL_URL` | Default trust/proof channel URL (`t.me/...`) |
| `PAYMNET_CHANNEL` | Channel ID for logging deposit requests |
| `WITHDRAW_CHANNEL` | Channel ID for withdrawal requests |
| `WITHDRAW_CHANNEL_LOG` | Channel ID for completed withdrawal logs |
| `WALLET` | TRON deposit wallet address |
| `DEFULT_ENTRY_PRIZE` | Default welcome balance for new users |
| `DEFULT_REFERRAL_BONUS` | Default reward per verified referral |
| `TEXT_LONG` | Max character length for configurable text fields |
| `DEFULT_RULES_TEXT` | Default rules message |
| `DEFULT_TRUST_TEXT` | Default trust/help message |

## Usage

Run the bot from the `bot/` directory:

```bash
cd bot
python main.py
```

### CLI Arguments (`bot/main.py`)

| Command | Description |
| :--- | :--- |
| `python main.py create-table` | Creates all SQLite tables in `database.db` |
| `python main.py defult-data` | Seeds default admins, `Configs`, and `DicePlan` entries |
| `python main.py` | Starts the Telegram bot and runs until disconnected |

### Bot Commands

- `/start` — Start the bot (supports `/start <user_id>` for referral links)
- `/admin` or `/panel` — Open the inline admin panel (admins only)
- `/cancel` — Cancel the current multi-step input flow
