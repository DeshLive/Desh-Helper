import asyncio
import json
import logging
import time

import aiohttp
from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command, CommandObject, CommandStart
from aiogram.exceptions import TelegramAPIError
from aiogram.types import CallbackQuery, Message

from desh_bot.ai_client import AIServiceError, get_ai_reply
from desh_bot.community import record_quiz_score
from desh_bot.config import Settings
from desh_bot.keyboards import (
    back_to_menu,
    feedback_cancel_button,
    language_menu,
    main_menu,
    question_options,
    quiz_menu,
    quiz_result_buttons,
)
from desh_bot.feedback import feedback_text
from desh_bot.locales import (
    DEFAULT_LANGUAGE,
    LOCALES,
    get_locale,
    section_prompt,
)
from desh_bot.quizzes import questions_for, quiz_labels

MAX_CONTEXT_MESSAGES = 12
MAX_FEEDBACK_LENGTH = 1000
FEEDBACK_COOLDOWN_SECONDS = 60


def create_router(
    settings: Settings,
    session: aiohttp.ClientSession,
) -> Router:
    router = Router()
    languages: dict[int, str] = {}
    sections: dict[int, str] = {}
    conversations: dict[int, list[dict[str, str]]] = {}
    quiz_sessions: dict[int, tuple[str, int, int]] = {}
    feedback_pending: set[int] = set()
    feedback_last_sent: dict[int, float] = {}

    def language_for(user_id: int) -> str:
        return languages.get(user_id, DEFAULT_LANGUAGE)

    @router.message(CommandStart())
    async def start(message: Message, command: CommandObject) -> None:
        user_id = message.from_user.id
        language = language_for(user_id)
        locale = get_locale(language)
        if command.args == "quiz":
            await message.answer(
                quiz_labels(language)["menu"],
                reply_markup=quiz_menu(language),
            )
            return
        if command.args and command.args.startswith("section_"):
            section = command.args.removeprefix("section_")
            if section in LOCALES[DEFAULT_LANGUAGE].sections:
                sections[user_id] = section
                await message.answer(
                    f"▶ {locale.sections[section]}\n"
                    f"{locale.section_descriptions[section]}\n\n"
                    f"{locale.input_hint}",
                    reply_markup=back_to_menu(locale),
                )
                return
        await message.answer(
            f"{locale.welcome}\n\n{locale.privacy_notice}",
            reply_markup=main_menu(
                locale,
                settings.human_contact_url,
                settings.website_url,
                settings.webapp_url,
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
                settings.webapp_url,
            ),
        )

    @router.message(Command("quiz"))
    async def show_quiz_menu(message: Message) -> None:
        language = language_for(message.from_user.id)
        await message.answer(
            quiz_labels(language)["menu"],
            reply_markup=quiz_menu(language),
        )

    @router.message(Command("myid"))
    async def show_telegram_id(message: Message) -> None:
        if message.chat.type != "private":
            await message.answer("For privacy, use /myid in a private chat with the bot.")
            return
        texts = feedback_text(language_for(message.from_user.id))
        await message.answer(
            texts["my_id"].format(user_id=message.from_user.id)
        )

    @router.message(Command("cancel"))
    async def cancel_feedback(message: Message) -> None:
        feedback_pending.discard(message.from_user.id)
        texts = feedback_text(language_for(message.from_user.id))
        await message.answer(texts["cancelled"])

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
        quiz_sessions.pop(callback.from_user.id, None)
        locale = get_locale(language)
        await callback.answer()
        await callback.message.answer(
            locale.menu_title,
            reply_markup=main_menu(
                locale,
                settings.human_contact_url,
                settings.website_url,
                settings.webapp_url,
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

    @router.callback_query(F.data == "menu:show")
    async def return_to_main_menu(callback: CallbackQuery) -> None:
        locale = get_locale(language_for(callback.from_user.id))
        await callback.answer()
        await callback.message.answer(
            locale.menu_title,
            reply_markup=main_menu(
                locale,
                settings.human_contact_url,
                settings.website_url,
                settings.webapp_url,
            ),
        )

    @router.callback_query(F.data == "feedback:start")
    async def start_feedback(callback: CallbackQuery) -> None:
        user_id = callback.from_user.id
        language = language_for(user_id)
        texts = feedback_text(language)
        if callback.message.chat.type != "private":
            await callback.answer("Open a private chat with DESH to send feedback.", show_alert=True)
            return
        if settings.creator_telegram_id is None:
            await callback.answer()
            await callback.message.answer(texts["not_configured"])
            return
        last_sent = feedback_last_sent.get(user_id, 0)
        if time.monotonic() - last_sent < FEEDBACK_COOLDOWN_SECONDS:
            await callback.answer(texts["rate_limited"], show_alert=True)
            return
        feedback_pending.add(user_id)
        await callback.answer()
        await callback.message.answer(
            texts["prompt"],
            reply_markup=feedback_cancel_button(language),
        )

    @router.callback_query(F.data == "feedback:cancel")
    async def cancel_feedback_button(callback: CallbackQuery) -> None:
        feedback_pending.discard(callback.from_user.id)
        texts = feedback_text(language_for(callback.from_user.id))
        await callback.answer()
        await callback.message.answer(texts["cancelled"])

    @router.callback_query(F.data == "quiz:menu")
    async def quiz_menu_callback(callback: CallbackQuery) -> None:
        language = language_for(callback.from_user.id)
        quiz_sessions.pop(callback.from_user.id, None)
        await callback.answer()
        await callback.message.answer(
            quiz_labels(language)["menu"],
            reply_markup=quiz_menu(language),
        )

    @router.message(F.web_app_data)
    async def handle_webapp_data(message: Message) -> None:
        try:
            data = json.loads(message.web_app_data.data)
        except (json.JSONDecodeError, TypeError):
            await message.answer("DESH Mini App sent invalid data. Please reopen it.")
            return
        if not isinstance(data, dict):
            await message.answer("DESH Mini App sent invalid data. Please reopen it.")
            return

        user_id = message.from_user.id
        language = language_for(user_id)
        if data.get("type") == "section":
            section = data.get("id")
            if (
                not isinstance(section, str)
                or section not in LOCALES[DEFAULT_LANGUAGE].sections
            ):
                await message.answer("Unknown DESH section. Please reopen the menu.")
                return
            sections[user_id] = section
            locale = get_locale(language)
            await message.answer(
                f"▶ {locale.sections[section]}\n"
                f"{locale.section_descriptions[section]}\n\n"
                f"{locale.input_hint}",
                reply_markup=back_to_menu(locale),
            )
            return
        if data.get("type") == "quiz":
            await message.answer(
                quiz_labels(language)["menu"],
                reply_markup=quiz_menu(language),
            )
            return
        await message.answer("Unknown DESH action. Please reopen the menu.")

    @router.callback_query(F.data.startswith("quiz:start:"))
    async def start_quiz(callback: CallbackQuery) -> None:
        quiz_id = callback.data.rsplit(":", maxsplit=1)[1]
        if quiz_id not in {"math", "geography", "english", "desh"}:
            await callback.answer("Unknown quiz", show_alert=True)
            return

        user_id = callback.from_user.id
        language = language_for(user_id)
        questions = questions_for(quiz_id, language)
        quiz_sessions[user_id] = (quiz_id, 0, 0)
        question = questions[0]
        text = f"1/{len(questions)}\n\n{question.prompt}"
        if quiz_id == "desh":
            text = f"{quiz_labels(language)['desh_note']}\n\n{text}"
        await callback.answer()
        await callback.message.answer(
            text,
            reply_markup=question_options(quiz_id, 0, question.options),
        )

    @router.callback_query(F.data.startswith("quiz:answer:"))
    async def answer_quiz_question(callback: CallbackQuery) -> None:
        parts = callback.data.split(":")
        if len(parts) != 5:
            await callback.answer("Invalid answer", show_alert=True)
            return
        _, _, quiz_id, question_value, option_value = parts
        try:
            question_index = int(question_value)
            option_index = int(option_value)
        except ValueError:
            await callback.answer("Invalid answer", show_alert=True)
            return

        user_id = callback.from_user.id
        session_state = quiz_sessions.get(user_id)
        if (
            session_state is None
            or session_state[0] != quiz_id
            or session_state[1] != question_index
        ):
            language = language_for(user_id)
            await callback.answer(quiz_labels(language)["stale"], show_alert=True)
            return

        language = language_for(user_id)
        labels = quiz_labels(language)
        questions = questions_for(quiz_id, language)
        if question_index >= len(questions):
            await callback.answer(labels["stale"], show_alert=True)
            return
        question = questions[question_index]
        if option_index < 0 or option_index >= len(question.options):
            await callback.answer("Invalid answer", show_alert=True)
            return

        score = session_state[2] + int(option_index == question.answer)
        next_index = question_index + 1
        await callback.answer()
        feedback = (
            f"{labels['correct'] if option_index == question.answer else labels['incorrect']}\n"
            f"{question.explanation}"
        )
        if next_index >= len(questions):
            quiz_sessions.pop(user_id, None)
            if settings.supabase_url and settings.supabase_service_role_key:
                try:
                    await record_quiz_score(
                        session,
                        settings.supabase_url,
                        settings.supabase_service_role_key,
                        user_id,
                        quiz_id,
                        score,
                        len(questions),
                    )
                except (aiohttp.ClientError, TimeoutError):
                    logging.exception("Could not save completed quiz score")
            await callback.message.answer(
                f"{feedback}\n\n"
                f"{labels['result'].format(score=score, total=len(questions))}",
                reply_markup=quiz_result_buttons(quiz_id, language),
            )
            return

        quiz_sessions[user_id] = (quiz_id, next_index, score)
        next_question = questions[next_index]
        await callback.message.answer(
            f"{feedback}\n\n{next_index + 1}/{len(questions)}\n\n"
            f"{next_question.prompt}",
            reply_markup=question_options(
                quiz_id,
                next_index,
                next_question.options,
            ),
        )

    @router.message(F.text)
    async def answer_message(message: Message) -> None:
        user_id = message.from_user.id
        language = language_for(user_id)
        locale = get_locale(language)
        if user_id in feedback_pending:
            text = message.text.strip()
            feedback = feedback_text(language)
            if len(text) > MAX_FEEDBACK_LENGTH:
                await message.answer(feedback["too_long"])
                return
            if settings.creator_telegram_id is None:
                feedback_pending.discard(user_id)
                await message.answer(feedback["not_configured"])
                return
            feedback_pending.discard(user_id)
            try:
                await message.bot.send_message(
                    settings.creator_telegram_id,
                    f"💭 Anonymous DESH feedback\n\n{text}",
                )
            except TelegramAPIError:
                logging.exception("Anonymous feedback delivery failed")
                await message.answer(feedback["delivery_failed"])
                return
            feedback_last_sent[user_id] = time.monotonic()
            await message.answer(feedback["sent"])
            return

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
