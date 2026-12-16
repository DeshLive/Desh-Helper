import asyncio
import logging

import aiohttp
from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import CallbackQuery, Message

from desh_bot.ai_client import AIServiceError, get_ai_reply
from desh_bot.config import Settings
from desh_bot.keyboards import back_to_menu, language_menu, main_menu
from desh_bot.locales import (
    DEFAULT_LANGUAGE,
    LOCALES,
    get_locale,
    section_prompt,
)

MAX_CONTEXT_MESSAGES = 12


def create_router(
    settings: Settings,
    session: aiohttp.ClientSession,
) -> Router:
    router = Router()
    languages: dict[int, str] = {}
    sections: dict[int, str] = {}
    conversations: dict[int, list[dict[str, str]]] = {}

    def language_for(user_id: int) -> str:
        return languages.get(user_id, DEFAULT_LANGUAGE)

    @router.message(CommandStart())
    async def start(message: Message) -> None:
        language = language_for(message.from_user.id)
        locale = get_locale(language)
        await message.answer(
            f"{locale.welcome}\n\n{locale.privacy_notice}",
            reply_markup=main_menu(
                locale,
                settings.human_contact_url,
                settings.website_url,
            ),
        )

    @router.message(Command("menu"))
    async def show_menu(message: Message) -> None:
        locale = get_locale(language_for(message.from_user.id))
        await message.answer(
            locale.menu_title,
            reply_markup=main_menu(
                locale,
                settings.human_contact_url,
                settings.website_url,
            ),
        )

    @router.message(Command("language"))
    async def choose_language(message: Message) -> None:
        locale = get_locale(language_for(message.from_user.id))
        await message.answer(locale.choose_language, reply_markup=language_menu())

    @router.message(Command("clear"))
    async def clear_history(message: Message) -> None:
        user_id = message.from_user.id
        conversations.pop(user_id, None)
        locale = get_locale(language_for(user_id))
        await message.answer(locale.history_cleared)

    @router.message(Command("help"))
    async def show_help(message: Message) -> None:
        locale = get_locale(language_for(message.from_user.id))
        await message.answer(locale.help_text, reply_markup=back_to_menu(locale))

    @router.callback_query(F.data == "language:choose")
    async def language_prompt(callback: CallbackQuery) -> None:
        locale = get_locale(language_for(callback.from_user.id))
        await callback.answer()
        await callback.message.answer(
            locale.choose_language,
            reply_markup=language_menu(),
        )

    @router.callback_query(F.data.startswith("language:"))
    async def set_language(callback: CallbackQuery) -> None:
        language = callback.data.split(":", maxsplit=1)[1]
        if language not in LOCALES:
            await callback.answer("Unknown language", show_alert=True)
            return
        languages[callback.from_user.id] = language
        locale = get_locale(language)
        await callback.answer()
        await callback.message.answer(
            locale.menu_title,
            reply_markup=main_menu(
                locale,
                settings.human_contact_url,
                settings.website_url,
            ),
        )

    @router.callback_query(F.data.startswith("section:"))
    async def select_section(callback: CallbackQuery) -> None:
        section = callback.data.split(":", maxsplit=1)[1]
        if section not in LOCALES[DEFAULT_LANGUAGE].sections:
            await callback.answer("Unknown section", show_alert=True)
            return
        user_id = callback.from_user.id
        sections[user_id] = section
        locale = get_locale(language_for(user_id))
        await callback.answer()
        await callback.message.answer(
            f"▶ {locale.sections[section]}\n"
            f"{locale.section_descriptions[section]}\n\n"
            f"{locale.input_hint}",
            reply_markup=back_to_menu(locale),
        )

    @router.callback_query(F.data == "chat:clear")
    async def clear_history_button(callback: CallbackQuery) -> None:
        conversations.pop(callback.from_user.id, None)
        locale = get_locale(language_for(callback.from_user.id))
        await callback.answer()
        await callback.message.answer(locale.history_cleared)

    @router.callback_query(F.data == "help:show")
    async def help_button(callback: CallbackQuery) -> None:
        locale = get_locale(language_for(callback.from_user.id))
        await callback.answer()
        await callback.message.answer(locale.help_text)

    @router.message(F.text)
    async def answer_message(message: Message) -> None:
        user_id = message.from_user.id
        language = language_for(user_id)
        locale = get_locale(language)
        conversation = conversations.setdefault(user_id, [])
        messages = [
            {"role": "system", "content": section_prompt(sections.get(user_id, "assistant"), language)},
            *conversation,
            {"role": "user", "content": message.text},
        ]
        try:
            answer = await get_ai_reply(
                session,
                api_key=settings.ai_api_key,
                api_url=settings.ai_api_url,
                model=settings.ai_model,
                messages=messages,
            )
        except AIServiceError:
            logging.exception("AI response failed")
            await message.answer(locale.ai_unavailable)
            return

        conversation.extend(
            [
                {"role": "user", "content": message.text},
                {"role": "assistant", "content": answer},
            ]
        )
        conversation[:] = conversation[-MAX_CONTEXT_MESSAGES:]
        await message.answer(answer)

    return router


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    settings = Settings.from_env()
    if not settings.ai_api_key:
        logging.warning("AI_API_KEY is not configured; AI replies will be unavailable")
    timeout = aiohttp.ClientTimeout(total=45)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        bot = Bot(token=settings.bot_token)
        dispatcher = Dispatcher()
        dispatcher.include_router(create_router(settings, session))
        try:
            await dispatcher.start_polling(bot)
        finally:
            await bot.session.close()


def run() -> None:
    asyncio.run(main())


if __name__ == "__main__":
    run()
