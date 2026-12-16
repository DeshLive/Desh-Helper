FEEDBACK_TEXT = {
    "en": {
        "button": "💭 Anonymous feedback",
        "prompt": (
            "Send your message for the DESH creator.\n"
            "The creator receives the text without your name or username. "
            "The bot processes your Telegram ID to deliver it and limit spam. "
            "Don't include private details or anything unsafe. Send /cancel to stop."
        ),
        "cancel": "Cancel",
        "sent": "Your feedback was delivered without your name or username.",
        "cancelled": "Feedback cancelled.",
        "too_long": "Please keep your message under 1,000 characters.",
        "rate_limited": "Please wait a minute before sending more feedback.",
        "not_configured": (
            "Anonymous feedback is not set up yet. You can contact the creator "
            "directly at @desh_contact."
        ),
        "delivery_failed": (
            "I couldn't deliver that message. Please try later or contact "
            "@desh_contact directly."
        ),
        "my_id": "Your Telegram ID is {user_id}. The creator can set this privately as CREATOR_TELEGRAM_ID.",
    },
    "ru": {
        "button": "💭 Анонимное мнение",
        "prompt": (
            "Напиши сообщение создателю DESH.\n"
            "Создатель получит текст без твоего имени и username. Бот обрабатывает "
            "твой Telegram ID, чтобы доставить сообщение и ограничить спам. "
            "Не указывай личные данные и не отправляй опасный контент. "
            "Команда /cancel — отменить."
        ),
        "cancel": "Отмена",
        "sent": "Сообщение доставлено без твоего имени и username.",
        "cancelled": "Отправка отменена.",
        "too_long": "Сократи сообщение до 1 000 символов.",
        "rate_limited": "Подожди минуту перед отправкой следующего сообщения.",
        "not_configured": (
            "Анонимные сообщения пока не настроены. Можно написать создателю "
            "напрямую: @desh_contact."
        ),
        "delivery_failed": (
            "Не удалось доставить сообщение. Попробуй позже или напиши "
            "@desh_contact напрямую."
        ),
        "my_id": "Твой Telegram ID: {user_id}. Создатель может указать его в настройке CREATOR_TELEGRAM_ID.",
    },
    "uk": {
        "button": "💭 Анонімний відгук",
        "prompt": (
            "Напиши повідомлення творцю DESH.\n"
            "Творець отримає текст без твого імені та username. Бот обробляє "
            "твій Telegram ID для доставки й обмеження спаму. Не додавай особисті "
            "дані чи небезпечний вміст. Команда /cancel — скасувати."
        ),
        "cancel": "Скасувати",
        "sent": "Повідомлення доставлено без твого імені та username.",
        "cancelled": "Надсилання скасовано.",
        "too_long": "Скороти повідомлення до 1 000 символів.",
        "rate_limited": "Зачекай хвилину перед наступним повідомленням.",
        "not_configured": (
            "Анонімні повідомлення ще не налаштовані. Можна написати творцю "
            "напряму: @desh_contact."
        ),
        "delivery_failed": (
            "Не вдалося доставити повідомлення. Спробуй пізніше або напиши "
            "@desh_contact напряму."
        ),
        "my_id": "Твій Telegram ID: {user_id}. Творець може вказати його в налаштуванні CREATOR_TELEGRAM_ID.",
    },
    "pl": {
        "button": "💭 Anonimowa opinia",
        "prompt": (
            "Napisz wiadomość do twórcy DESH.\n"
            "Twórca otrzyma tekst bez twojego imienia i nazwy użytkownika. Bot "
            "przetwarza Telegram ID, aby dostarczyć wiadomość i ograniczyć spam. "
            "Nie podawaj prywatnych danych ani niebezpiecznych treści. "
            "Wpisz /cancel, aby anulować."
        ),
        "cancel": "Anuluj",
        "sent": "Wiadomość została dostarczona bez twojego imienia i nazwy użytkownika.",
        "cancelled": "Wysyłanie anulowano.",
        "too_long": "Skróć wiadomość do 1 000 znaków.",
        "rate_limited": "Odczekaj minutę przed wysłaniem kolejnej wiadomości.",
        "not_configured": (
            "Anonimowe wiadomości nie są jeszcze skonfigurowane. Możesz napisać "
            "bezpośrednio do twórcy: @desh_contact."
        ),
        "delivery_failed": (
            "Nie udało się dostarczyć wiadomości. Spróbuj później lub napisz "
            "bezpośrednio do @desh_contact."
        ),
        "my_id": "Twój Telegram ID: {user_id}. Twórca może ustawić go prywatnie jako CREATOR_TELEGRAM_ID.",
    },
}


def feedback_text(language: str) -> dict[str, str]:
    return FEEDBACK_TEXT.get(language, FEEDBACK_TEXT["en"])
