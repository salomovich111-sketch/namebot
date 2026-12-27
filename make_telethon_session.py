import asyncio
import getpass
import os

from telethon import TelegramClient
from telethon.errors import SessionPasswordNeededError
from telethon.sessions import StringSession


async def main():
    api_id_text = os.getenv("TG_API_ID", "").strip() or input("TG_API_ID: ").strip()
    api_hash = os.getenv("TG_API_HASH", "").strip() or getpass.getpass("TG_API_HASH: ").strip()
    if not api_id_text.isdigit() or not api_hash:
        raise SystemExit("TG_API_ID yoki TG_API_HASH noto'g'ri.")

    phone = input("Gift yuboruvchi akkaunt telefon raqami (+998...): ").strip()
    client = TelegramClient(StringSession(), int(api_id_text), api_hash)
    await client.connect()
    try:
        sent = await client.send_code_request(phone)
        code = getpass.getpass("Telegram tasdiqlash kodi (ekranda ko'rinmaydi): ").strip()
        try:
            await client.sign_in(phone=phone, code=code, phone_code_hash=sent.phone_code_hash)
        except SessionPasswordNeededError:
            password = getpass.getpass("Telegram 2FA paroli (ekranda ko'rinmaydi): ")
            await client.sign_in(password=password)

        if not await client.is_user_authorized():
            raise SystemExit("Akkaunt tasdiqlanmadi.")

        print("\nTG_SESSION (MAXFIY — Render Environment'ga o'zingiz kiriting):")
        print(client.session.save())
        print("\nBu qiymatni GitHub'ga, chatga yoki begona odamlarga yubormang.")
    finally:
        await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
