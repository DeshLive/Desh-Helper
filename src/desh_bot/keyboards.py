from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from desh_bot.locales import LOCALES, Locale


def main_menu(locale: Locale, human_contact_url: str) -> InlineKeyboardMarkup:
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
                text=locale.contact_button,
                url=human_contact_url,
            )
            if human_contact_url
            else InlineKeyboardButton(
                text=locale.contact_button,
                callback_data="contact:human",
            )
        ]
    )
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
