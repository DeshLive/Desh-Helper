from dataclasses import dataclass


@dataclass(frozen=True)
class Locale:
    name: str
    welcome: str
    choose_language: str
    menu_title: str
    sections: dict[str, str]
    section_descriptions: dict[str, str]
    language_button: str
    clear_button: str
    contact_button: str
    website_button: str
    miniapp_button: str
    help_button: str
    input_hint: str
    history_cleared: str
    ai_unavailable: str
    privacy_notice: str
    help_text: str


LOCALES: dict[str, Locale] = {
    "en": Locale(
        name="English",
        welcome=(
            "⚡ DESH // ONLINE ⚡\n"
            "YOUR WORLD. YOUR PLACE.\n\n"
            "I'm your AI companion. Pick a section or just ask a question."
        ),
        choose_language="🌐 LANGUAGE SETTINGS // Choose your language:",
        menu_title="🟢 SYSTEM READY // What do you need today?",
        sections={
            "assistant": "⚡ AI Assistant",
            "education": "📚 Study Zone",
            "relationships": "💬 Relationships",
            "space": "🌙 My Space",
            "tools": "🧰 Quick Tools",
            "translator": "🌐 AI Translator",
        },
        section_descriptions={
            "assistant": "Ask about everyday life, ideas, or decisions.",
            "education": "Work through homework and understand how to solve it.",
            "relationships": "Think through a conversation, conflict, or breakup.",
            "space": "Talk through feelings in a supportive, non-judgmental space.",
            "tools": "Get help with practical everyday questions.",
            "translator": "Send text and name the language you want it translated into.",
        },
        language_button="🌐 Language",
        clear_button="🧹 Clear chat",
        contact_button="💬 Talk to the creator",
        website_button="🖥 DESH Website",
        miniapp_button="🌌 Open DESH World",
        help_button="ℹ️ Help",
        input_hint="Type your question here. Use /menu to switch sections.",
        history_cleared="Your chat context has been cleared.",
        ai_unavailable="AI is temporarily unavailable. Please try again later.",
        privacy_notice=(
            "🔒 Privacy first: don't share passwords, your address, phone number, "
            "or other private details. Messages are sent to the AI provider. "
            "DESH is not a doctor or psychologist."
        ),
        help_text=(
            "⚡ DESH // HELP\nChoose a section from /menu, change language with "
            "/language, play a quiz with /quiz, or clear chat context with /clear. Send a message to ask "
            "for help. For immediate danger, contact local emergency services or "
            "a trusted adult."
        ),
    ),
    "ru": Locale(
        name="Русский",
        welcome=(
            "⚡ DESH // В СЕТИ ⚡\n"
            "ТВОЙ МИР. ТВОЁ МЕСТО.\n\n"
            "Я твой ИИ-помощник. Выбери раздел или просто задай вопрос."
        ),
        choose_language="🌐 НАСТРОЙКА ЯЗЫКА // Выбери язык:",
        menu_title="🟢 СИСТЕМА В СЕТИ // Что тебе нужно?",
        sections={
            "assistant": "⚡ ИИ-помощник",
            "education": "📚 Учёба",
            "relationships": "💬 Отношения",
            "space": "🌙 Моё пространство",
            "tools": "🧰 Быстрые инструменты",
            "translator": "🌐 ИИ-переводчик",
        },
        section_descriptions={
            "assistant": "Спроси о повседневной жизни, идеях или сложном решении.",
            "education": "Разберём домашнее задание и объясним ход решения.",
            "relationships": "Обсудим разговор, конфликт или расставание.",
            "space": "Можно спокойно рассказать о чувствах — без осуждения.",
            "tools": "Помогу разобраться с практичными повседневными вопросами.",
            "translator": "Пришли текст и укажи, на какой язык его перевести.",
        },
        language_button="🌐 Язык",
        clear_button="🧹 Очистить чат",
        contact_button="💬 Написать создателю",
        website_button="🖥 Сайт DESH",
        miniapp_button="🌌 Открыть мир DESH",
        help_button="ℹ️ Помощь",
        input_hint="Напиши вопрос сообщением. Команда /menu — вернуться к разделам.",
        history_cleared="Контекст переписки очищен.",
        ai_unavailable="ИИ временно недоступен. Попробуй позже.",
        privacy_notice=(
            "🔒 Сначала приватность: не отправляй пароли, адрес, номер телефона "
            "и другие личные данные. Сообщения передаются провайдеру ИИ. "
            "DESH не заменяет врача или психолога."
        ),
        help_text=(
            "⚡ DESH // ПОМОЩЬ\nВыбери раздел через /menu, смени язык командой "
            "или тест через /quiz, смени язык командой /language или очисти контекст "
            "командой /clear. Просто отправь сообщение, "
            "чтобы спросить. При непосредственной опасности обратись в экстренную "
            "службу или к надёжному взрослому."
        ),
    ),
    "uk": Locale(
        name="Українська",
        welcome=(
            "⚡ DESH // У МЕРЕЖІ ⚡\n"
            "ТВІЙ СВІТ. ТВОЄ МІСЦЕ.\n\n"
            "Я твій ШІ-помічник. Обери розділ або просто постав запитання."
        ),
        choose_language="🌐 НАЛАШТУВАННЯ МОВИ // Обери мову:",
        menu_title="🟢 СИСТЕМА В МЕРЕЖІ // Що тобі потрібно?",
        sections={
            "assistant": "⚡ ШІ-помічник",
            "education": "📚 Навчання",
            "relationships": "💬 Стосунки",
            "space": "🌙 Мій простір",
            "tools": "🧰 Швидкі інструменти",
            "translator": "🌐 ШІ-перекладач",
        },
        section_descriptions={
            "assistant": "Запитай про повсякденне життя, ідеї чи непросте рішення.",
            "education": "Розберемо домашнє завдання та пояснимо хід розв’язання.",
            "relationships": "Обговоримо розмову, конфлікт або розставання.",
            "space": "Можна спокійно розповісти про почуття — без осуду.",
            "tools": "Допоможу з практичними повсякденними питаннями.",
            "translator": "Надішли текст і вкажи, якою мовою його перекласти.",
        },
        language_button="🌐 Мова",
        clear_button="🧹 Очистити чат",
        contact_button="💬 Написати творцю",
        website_button="🖥 Сайт DESH",
        miniapp_button="🌌 Відкрити світ DESH",
        help_button="ℹ️ Допомога",
        input_hint="Напиши запитання. Команда /menu — повернутися до розділів.",
        history_cleared="Контекст листування очищено.",
        ai_unavailable="ШІ тимчасово недоступний. Спробуй пізніше.",
        privacy_notice=(
            "🔒 Спочатку приватність: не надсилай паролі, адресу, номер телефону "
            "чи інші особисті дані. Повідомлення передаються провайдеру ШІ. "
            "DESH не замінює лікаря чи психолога."
        ),
        help_text=(
            "⚡ DESH // ДОПОМОГА\nОбери розділ через /menu, зміни мову командою "
            "або тест через /quiz, зміни мову командою /language чи очисти контекст "
            "через /clear. Надішли повідомлення, щоб "
            "поставити запитання. У разі небезпеки звернися до місцевої екстреної "
            "служби або дорослого, якому довіряєш."
        ),
    ),
    "pl": Locale(
        name="Polski",
        welcome=(
            "⚡ DESH // ONLINE ⚡\n"
            "TWÓJ ŚWIAT. TWOJE MIEJSCE.\n\n"
            "Jestem twoim asystentem AI. Wybierz sekcję lub po prostu zapytaj."
        ),
        choose_language="🌐 USTAWIENIA JĘZYKA // Wybierz język:",
        menu_title="🟢 SYSTEM GOTOWY // Czego dziś potrzebujesz?",
        sections={
            "assistant": "⚡ Asystent AI",
            "education": "📚 Nauka",
            "relationships": "💬 Relacje",
            "space": "🌙 Moja przestrzeń",
            "tools": "🧰 Szybkie narzędzia",
            "translator": "🌐 Tłumacz AI",
        },
        section_descriptions={
            "assistant": "Zapytaj o codzienne sprawy, pomysły lub trudną decyzję.",
            "education": "Przejdziemy przez zadanie i wyjaśnimy rozwiązanie.",
            "relationships": "Porozmawiajmy o rozmowie, konflikcie lub rozstaniu.",
            "space": "Możesz spokojnie opowiedzieć o uczuciach, bez oceniania.",
            "tools": "Pomoc w praktycznych, codziennych pytaniach.",
            "translator": "Wyślij tekst i podaj język, na który mam go przetłumaczyć.",
        },
        language_button="🌐 Język",
        clear_button="🧹 Wyczyść czat",
        contact_button="💬 Napisz do twórcy",
        website_button="🖥 Strona DESH",
        miniapp_button="🌌 Otwórz świat DESH",
        help_button="ℹ️ Pomoc",
        input_hint="Napisz pytanie. Użyj /menu, aby wrócić do sekcji.",
        history_cleared="Kontekst rozmowy został wyczyszczony.",
        ai_unavailable="AI jest chwilowo niedostępne. Spróbuj ponownie później.",
        privacy_notice=(
            "🔒 Prywatność przede wszystkim: nie podawaj haseł, adresu, numeru "
            "telefonu ani innych prywatnych danych. Wiadomości są wysyłane do "
            "dostawcy AI. DESH nie zastępuje lekarza ani psychologa."
        ),
        help_text=(
            "⚡ DESH // POMOC\nWybierz sekcję przez /menu, zmień język poleceniem "
            "lub quiz przez /quiz, zmień język poleceniem /language albo wyczyść "
            "kontekst przez /clear. Wyślij wiadomość, aby "
            "zapytać. W bezpośrednim niebezpieczeństwie skontaktuj się z lokalnymi "
            "służbami ratunkowymi lub zaufaną osobą dorosłą."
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
        "Be warm, clear, respectful, and non-judgmental. Use short paragraphs, "
        "simple language, and practical next steps. Avoid unnecessary jargon. "
        "Do not ask for identifying or sensitive personal information. You are not "
        "a doctor, therapist, or emergency service; do not diagnose. If the user "
        "may be in immediate danger, encourage them to contact local emergency "
        "services and a trusted adult now. Do not claim to have contacted anyone "
        f"for them. Reply in the selected language ({get_locale(language).name}). "
        f"{directions.get(section, directions['assistant'])}"
    )
