from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from desh_bot.locales import LOCALES, Locale
from desh_bot.quizzes import quiz_labels


def main_menu(
    locale: Locale,
    human_contact_url: str,
    website_url: str,
) -> InlineKeyboardMarkup:
    rows = [
        [
            InlineKeyboardButton(
                text=locale.sections[section],
                callback_data=f"section:{section}",
            )
        ]
        for section in (
            "assistant",
            "education",
            "relationships",
            "space",
            "tools",
            "translator",
        )
    ]
    rows.append(
        [
            InlineKeyboardButton(
                text=quiz_labels(locale_code_for(locale))["button"],
                callback_data="quiz:menu",
            )
        ]
    )
    links = []
    if human_contact_url:
        links.append(
            InlineKeyboardButton(text=locale.contact_button, url=human_contact_url)
        )
    if website_url:
        links.append(InlineKeyboardButton(text=locale.website_button, url=website_url))
    if links:
        rows.append(links)
    rows.append(
        [
            InlineKeyboardButton(
                text=locale.language_button,
                callback_data="language:choose",
            ),
            InlineKeyboardButton(
                text=locale.clear_button,
                callback_data="chat:clear",
            ),
        ]
    )
    return InlineKeyboardMarkup(inline_keyboard=rows)


def language_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=locale.name,
                    callback_data=f"language:{code}",
                )
            ]
            for code, locale in LOCALES.items()
        ]
    )


def locale_code_for(locale: Locale) -> str:
    return next(
        (code for code, candidate in LOCALES.items() if candidate == locale),
        "en",
    )


def quiz_menu(language: str) -> InlineKeyboardMarkup:
    labels = quiz_labels(language)
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=labels[quiz_id],
                    callback_data=f"quiz:start:{quiz_id}",
                )
            ]
            for quiz_id in ("math", "geography", "english", "desh")
        ]
    )


def question_options(
    quiz_id: str,
    question_index: int,
    options: tuple[str, ...],
) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=option,
                    callback_data=f"quiz:answer:{quiz_id}:{question_index}:{option_index}",
                )
            ]
            for option_index, option in enumerate(options)
        ]
    )


def quiz_result_buttons(quiz_id: str, language: str) -> InlineKeyboardMarkup:
    labels = quiz_labels(language)
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=labels["retry"],
                    callback_data=f"quiz:start:{quiz_id}",
                ),
                InlineKeyboardButton(
                    text=labels["back"],
                    callback_data="menu:show",
                ),
            ]
        ]
    )


def back_to_menu(locale: Locale) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=locale.help_button,
                    callback_data="help:show",
                )
            ]
        ]
    )
