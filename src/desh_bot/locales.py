from dataclasses import dataclass


@dataclass(frozen=True)
class Locale:
    name: str
    welcome: str
    choose_language: str
    menu_title: str
    sections: dict[str, str]
    language_button: str
    clear_button: str
    contact_button: str
    help_button: str
    input_hint: str
    history_cleared: str
    contact_unavailable: str
    ai_unavailable: str
    privacy_notice: str
    help_text: str


LOCALES: dict[str, Locale] = {
    "en": Locale(
        name="English",
        welcome="DESH — your world, your place.\n\nI'm an AI assistant. What would you like help with?",
        choose_language="Choose your language:",
        menu_title="What do you need today?",
        sections={
            "assistant": "AI Assistant",
            "education": "Education",
            "relationships": "Relationships",
            "space": "My Space",
            "tools": "World Tools",
            "translator": "AI Translator",
        },
        language_button="🌐 Language",
        clear_button="🧹 Clear chat",
        contact_button="💬 Talk to a person",
        help_button="ℹ️ Help",
        input_hint="Send your message here. Use /menu to choose another section.",
        history_cleared="Your chat context has been cleared.",
        contact_unavailable="The creator's contact hasn't been set up yet.",
        ai_unavailable="AI is temporarily unavailable. Please try again later.",
        privacy_notice=(
            "Please don't share passwords, your address, phone number, or other "
            "private details. Your message is sent to the configured AI provider. "
            "DESH is not a doctor or psychologist."
        ),
        help_text=(
            "DESH offers AI help with everyday questions, school, relationships, "
            "personal concerns, and translation. Use /menu, /language, or /clear. "
            "For immediate danger, contact local emergency services or a trusted adult."
        ),
    ),
    "ru": Locale(
        name="Русский",
        welcome="DESH — твой мир, твоё место.\n\nЯ ИИ-помощник. С чем помочь?",
        choose_language="Выбери язык:",
        menu_title="Что тебе нужно сегодня?",
        sections={
            "assistant": "ИИ-помощник",
            "education": "Учёба",
            "relationships": "Отношения",
            "space": "Моё пространство",
            "tools": "Полезные инструменты",
            "translator": "ИИ-переводчик",
        },
        language_button="🌐 Язык",
        clear_button="🧹 Очистить чат",
        contact_button="💬 Написать человеку",
        help_button="ℹ️ Помощь",
        input_hint="Напиши сообщение. Используй /menu, чтобы выбрать другой раздел.",
        history_cleared="Контекст переписки очищен.",
        contact_unavailable="Контакт создателя пока не настроен.",
        ai_unavailable="ИИ временно недоступен. Попробуй позже.",
        privacy_notice=(
            "Не отправляй пароли, адрес, номер телефона и другие личные данные. "
            "Твоё сообщение передаётся настроенному провайдеру ИИ. "
            "DESH не заменяет врача или психолога."
        ),
        help_text=(
            "DESH помогает с повседневными вопросами, учёбой, отношениями, "
            "личными переживаниями и переводом. Команды: /menu, /language, /clear. "
            "При непосредственной опасности обратись в местную экстренную службу "
            "или к надёжному взрослому."
        ),
    ),
    "uk": Locale(
        name="Українська",
        welcome="DESH — твій світ, твоє місце.\n\nЯ ШІ-помічник. Чим допомогти?",
        choose_language="Обери мову:",
        menu_title="Що тобі потрібно сьогодні?",
        sections={
            "assistant": "ШІ-помічник",
            "education": "Навчання",
            "relationships": "Стосунки",
            "space": "Мій простір",
            "tools": "Корисні інструменти",
            "translator": "ШІ-перекладач",
        },
        language_button="🌐 Мова",
        clear_button="🧹 Очистити чат",
        contact_button="💬 Написати людині",
        help_button="ℹ️ Допомога",
        input_hint="Напиши повідомлення. Використай /menu, щоб обрати інший розділ.",
        history_cleared="Контекст листування очищено.",
        contact_unavailable="Контакт творця ще не налаштовано.",
        ai_unavailable="ШІ тимчасово недоступний. Спробуй пізніше.",
        privacy_notice=(
            "Не надсилай паролі, адресу, номер телефону чи інші особисті дані. "
            "Твоє повідомлення передається налаштованому провайдеру ШІ. "
            "DESH не замінює лікаря чи психолога."
        ),
        help_text=(
            "DESH допомагає з повсякденними питаннями, навчанням, стосунками, "
            "особистими переживаннями та перекладом. Команди: /menu, /language, /clear. "
            "У разі безпосередньої небезпеки звернися до місцевої екстреної служби "
            "або дорослого, якому довіряєш."
        ),
    ),
    "pl": Locale(
        name="Polski",
        welcome="DESH — twój świat, twoje miejsce.\n\nJestem asystentem AI. W czym pomóc?",
        choose_language="Wybierz język:",
        menu_title="Czego dziś potrzebujesz?",
        sections={
            "assistant": "Asystent AI",
            "education": "Nauka",
            "relationships": "Relacje",
            "space": "Moja przestrzeń",
            "tools": "Przydatne narzędzia",
            "translator": "Tłumacz AI",
        },
        language_button="🌐 Język",
        clear_button="🧹 Wyczyść czat",
        contact_button="💬 Porozmawiaj z człowiekiem",
        help_button="ℹ️ Pomoc",
        input_hint="Napisz wiadomość. Użyj /menu, aby wybrać inną sekcję.",
        history_cleared="Kontekst rozmowy został wyczyszczony.",
        contact_unavailable="Kontakt z twórcą nie jest jeszcze skonfigurowany.",
        ai_unavailable="AI jest chwilowo niedostępne. Spróbuj ponownie później.",
        privacy_notice=(
            "Nie udostępniaj haseł, adresu, numeru telefonu ani innych prywatnych "
            "danych. Twoja wiadomość jest wysyłana do skonfigurowanego dostawcy AI. "
            "DESH nie zastępuje lekarza ani psychologa."
        ),
        help_text=(
            "DESH pomaga w codziennych pytaniach, nauce, relacjach, osobistych "
            "problemach i tłumaczeniu. Polecenia: /menu, /language, /clear. "
            "W bezpośrednim niebezpieczeństwie skontaktuj się z lokalnymi służbami "
            "ratunkowymi lub zaufaną osobą dorosłą."
        ),
    ),
}

DEFAULT_LANGUAGE = "en"


def get_locale(language: str) -> Locale:
    return LOCALES.get(language, LOCALES[DEFAULT_LANGUAGE])


def section_prompt(section: str, language: str) -> str:
    directions = {
        "assistant": "Help with the user's everyday question in a friendly, clear way.",
        "education": (
            "Help the user learn: explain reasoning step by step and guide them "
            "instead of only giving a homework answer."
        ),
        "relationships": (
            "Offer empathetic, non-judgmental communication advice. Respect "
            "boundaries and never pressure the user to disclose personal details."
        ),
        "space": (
            "Listen with empathy and help the user name feelings. Do not diagnose "
            "or present yourself as a therapist."
        ),
        "tools": "Help with practical everyday questions and explain any assumptions.",
        "translator": (
            "Translate the user's text. If they specify a target language, use it; "
            "otherwise translate into the selected interface language."
        ),
    }
    return (
        "You are DESH, a supportive, age-appropriate AI assistant for teenagers. "
        "Be warm, clear, respectful, and non-judgmental. Do not ask for identifying "
        "or sensitive personal information. You are not a doctor, therapist, or "
        "emergency service; do not diagnose. If the user may be in immediate danger, "
        "encourage them to contact local emergency services and a trusted adult now. "
        "Do not claim to have contacted anyone for them. Reply in the selected "
        f"language ({get_locale(language).name}). {directions.get(section, directions['assistant'])}"
    )
