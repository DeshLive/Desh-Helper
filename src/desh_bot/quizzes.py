from dataclasses import dataclass


@dataclass(frozen=True)
class Question:
    prompt: str
    options: tuple[str, ...]
    answer: int
    explanation: str


QUIZ_LABELS = {
    "en": {
        "button": "🎮 Tests & quizzes",
        "menu": "🎮 QUIZ ARCADE // Pick a challenge:",
        "math": "➗ Math",
        "geography": "🌍 Geography",
        "english": "🔤 English",
        "desh": "⚡ How well do you know DESH?",
        "next": "Next question",
        "correct": "✅ Correct!",
        "incorrect": "💡 Not quite.",
        "result": "🏁 Challenge complete: {score}/{total} correct.",
        "retry": "Play again",
        "back": "Back to menu",
        "stale": "That quiz has ended. Open the quiz menu to start again.",
        "desh_note": (
            "This light quiz shares only general interests—not birthdays, "
            "family members, or relationship details."
        ),
    },
    "ru": {
        "button": "🎮 Тесты и викторины",
        "menu": "🎮 АРКАДА // Выбери испытание:",
        "math": "➗ Математика",
        "geography": "🌍 География",
        "english": "🔤 Английский",
        "desh": "⚡ Как хорошо ты знаешь DESH?",
        "next": "Следующий вопрос",
        "correct": "✅ Верно!",
        "incorrect": "💡 Не совсем.",
        "result": "🏁 Испытание пройдено: {score} из {total} верно.",
        "retry": "Сыграть ещё",
        "back": "В главное меню",
        "stale": "Эта викторина завершена. Открой меню тестов, чтобы начать снова.",
        "desh_note": (
            "Здесь только общие интересы — без даты рождения, имён близких "
            "и подробностей отношений."
        ),
    },
    "uk": {
        "button": "🎮 Тести та вікторини",
        "menu": "🎮 АРКАДА // Обери випробування:",
        "math": "➗ Математика",
        "geography": "🌍 Географія",
        "english": "🔤 Англійська",
        "desh": "⚡ Як добре ти знаєш DESH?",
        "next": "Наступне запитання",
        "correct": "✅ Правильно!",
        "incorrect": "💡 Не зовсім.",
        "result": "🏁 Випробування завершено: {score} з {total} правильно.",
        "retry": "Спробувати ще",
        "back": "До головного меню",
        "stale": "Цю вікторину завершено. Відкрий меню тестів, щоб почати знову.",
        "desh_note": (
            "Тут лише загальні інтереси — без дати народження, імен близьких "
            "і подробиць стосунків."
        ),
    },
    "pl": {
        "button": "🎮 Testy i quizy",
        "menu": "🎮 ARKADA // Wybierz wyzwanie:",
        "math": "➗ Matematyka",
        "geography": "🌍 Geografia",
        "english": "🔤 Angielski",
        "desh": "⚡ Jak dobrze znasz DESH?",
        "next": "Następne pytanie",
        "correct": "✅ Dobrze!",
        "incorrect": "💡 Nie całkiem.",
        "result": "🏁 Wyzwanie ukończone: {score}/{total} poprawnych.",
        "retry": "Zagraj ponownie",
        "back": "Wróć do menu",
        "stale": "Ten quiz się zakończył. Otwórz menu quizów, aby zacząć ponownie.",
        "desh_note": (
            "Ten quiz zawiera tylko ogólne zainteresowania — bez dat urodzenia, "
            "imion bliskich i szczegółów relacji."
        ),
    },
}


QUIZZES: dict[str, dict[str, tuple[Question, ...]]] = {
    "math": {
        "en": (
            Question(
                "What is 3/4 + 1/2?",
                ("1", "1 1/4", "1 1/2", "2"),
                1,
                "3/4 + 1/2 = 3/4 + 2/4 = 5/4 = 1 1/4.",
            ),
            Question(
                "Solve: 2x + 3 = 11",
                ("x = 3", "x = 4", "x = 7", "x = 14"),
                1,
                "Subtract 3 to get 2x = 8, then divide by 2: x = 4.",
            ),
        ),
        "ru": (
            Question(
                "Сколько будет 3/4 + 1/2?",
                ("1", "1 1/4", "1 1/2", "2"),
                1,
                "3/4 + 1/2 = 3/4 + 2/4 = 5/4 = 1 1/4.",
            ),
            Question(
                "Реши уравнение: 2x + 3 = 11",
                ("x = 3", "x = 4", "x = 7", "x = 14"),
                1,
                "Вычитаем 3: 2x = 8. Делим на 2: x = 4.",
            ),
        ),
        "uk": (
            Question(
                "Скільки буде 3/4 + 1/2?",
                ("1", "1 1/4", "1 1/2", "2"),
                1,
                "3/4 + 1/2 = 3/4 + 2/4 = 5/4 = 1 1/4.",
            ),
            Question(
                "Розв’яжи рівняння: 2x + 3 = 11",
                ("x = 3", "x = 4", "x = 7", "x = 14"),
                1,
                "Віднімаємо 3: 2x = 8. Ділимо на 2: x = 4.",
            ),
        ),
        "pl": (
            Question(
                "Ile wynosi 3/4 + 1/2?",
                ("1", "1 1/4", "1 1/2", "2"),
                1,
                "3/4 + 1/2 = 3/4 + 2/4 = 5/4 = 1 1/4.",
            ),
            Question(
                "Rozwiąż równanie: 2x + 3 = 11",
                ("x = 3", "x = 4", "x = 7", "x = 14"),
                1,
                "Odejmij 3: 2x = 8. Podziel przez 2: x = 4.",
            ),
        ),
    },
    "geography": {
        "en": (
            Question(
                "What is the capital of Australia?",
                ("Sydney", "Canberra", "Melbourne", "Perth"),
                1,
                "Canberra is Australia's capital; Sydney is its largest city.",
            ),
            Question(
                "Which is the largest ocean on Earth?",
                ("Atlantic", "Indian", "Pacific", "Arctic"),
                2,
                "The Pacific Ocean is the largest and deepest ocean.",
            ),
        ),
        "ru": (
            Question(
                "Какой город — столица Австралии?",
                ("Сидней", "Канберра", "Мельбурн", "Перт"),
                1,
                "Столица Австралии — Канберра, а Сидней — её крупнейший город.",
            ),
            Question(
                "Какой океан самый большой на Земле?",
                ("Атлантический", "Индийский", "Тихий", "Северный Ледовитый"),
                2,
                "Тихий океан — самый большой и глубокий.",
            ),
        ),
        "uk": (
            Question(
                "Яке місто є столицею Австралії?",
                ("Сідней", "Канберра", "Мельбурн", "Перт"),
                1,
                "Столиця Австралії — Канберра, а Сідней — її найбільше місто.",
            ),
            Question(
                "Який океан найбільший на Землі?",
                ("Атлантичний", "Індійський", "Тихий", "Північний Льодовитий"),
                2,
                "Тихий океан — найбільший і найглибший.",
            ),
        ),
        "pl": (
            Question(
                "Jakie miasto jest stolicą Australii?",
                ("Sydney", "Canberra", "Melbourne", "Perth"),
                1,
                "Stolicą Australii jest Canberra, a Sydney to jej największe miasto.",
            ),
            Question(
                "Który ocean jest największy na Ziemi?",
                ("Atlantycki", "Indyjski", "Spokojny", "Arktyczny"),
                2,
                "Ocean Spokojny jest największym i najgłębszym oceanem.",
            ),
        ),
    },
    "english": {
        "en": (
            Question(
                "Choose the correct past tense: “Yesterday I ___ to school.”",
                ("go", "goes", "went", "going"),
                2,
                "“Went” is the past tense of the irregular verb “go.”",
            ),
            Question(
                "Choose the correct word: “___ going to join us.”",
                ("Their", "There", "They're", "Theirs"),
                2,
                "“They're” means “they are”: “They are going to join us.”",
            ),
        ),
        "ru": (
            Question(
                "Выбери правильную форму прошедшего времени: “Yesterday I ___ to school.”",
                ("go", "goes", "went", "going"),
                2,
                "“Went” — неправильная форма прошедшего времени глагола “go”.",
            ),
            Question(
                "Выбери слово: “___ going to join us.”",
                ("Their", "There", "They're", "Theirs"),
                2,
                "“They're” = “they are”: «Они собираются присоединиться к нам».",
            ),
        ),
        "uk": (
            Question(
                "Обери правильну форму минулого часу: “Yesterday I ___ to school.”",
                ("go", "goes", "went", "going"),
                2,
                "“Went” — неправильна форма минулого часу дієслова “go”.",
            ),
            Question(
                "Обери слово: “___ going to join us.”",
                ("Their", "There", "They're", "Theirs"),
                2,
                "“They're” = “they are”: «Вони збираються приєднатися до нас».",
            ),
        ),
        "pl": (
            Question(
                "Wybierz poprawny czas przeszły: “Yesterday I ___ to school.”",
                ("go", "goes", "went", "going"),
                2,
                "“Went” to nieregularna forma czasu przeszłego czasownika “go”.",
            ),
            Question(
                "Wybierz słowo: “___ going to join us.”",
                ("Their", "There", "They're", "Theirs"),
                2,
                "“They're” = “they are”: «Oni do nas dołączą».",
            ),
        ),
    },
    "desh": {
        "en": (
            Question(
                "What is DESH's motto?",
                ("Your world. Your place.", "Learn fast. Win big.", "Code every day.", "Travel the world."),
                0,
                "DESH means: Your world. Your place.",
            ),
            Question(
                "Which set matches the creator's shared interests?",
                ("Cooking, chess, and sailing", "Business, coding, and motorcycles", "Art, dance, and hiking", "Music, films, and cooking"),
                1,
                "The creator shared an interest in business, programming, and motorcycles.",
            ),
            Question(
                "Which games did the creator name as favorites?",
                ("Dota and Rust", "Counter-Strike and Brawl Stars", "Minecraft and Roblox", "Only Cyberpunk"),
                0,
                "Dota and Rust were named as favorite games.",
            ),
        ),
        "ru": (
            Question(
                "Какой слоган у DESH?",
                ("Твой мир. Твоё место.", "Учись быстро. Побеждай.", "Код каждый день.", "Путешествуй по миру."),
                0,
                "Слоган DESH: «Твой мир. Твоё место».",
            ),
            Question(
                "Какие увлечения назвал создатель?",
                ("Кулинария, шахматы и парусный спорт", "Бизнес, программирование и мотоциклы", "Искусство, танцы и походы", "Музыка, кино и готовка"),
                1,
                "Создатель рассказал об интересе к бизнесу, программированию и мотоциклам.",
            ),
            Question(
                "Какие игры создатель назвал любимыми?",
                ("Dota и Rust", "Counter-Strike и Brawl Stars", "Minecraft и Roblox", "Только Cyberpunk"),
                0,
                "Среди любимых игр были названы Dota и Rust.",
            ),
        ),
        "uk": (
            Question(
                "Яке гасло DESH?",
                ("Твій світ. Твоє місце.", "Навчайся швидко. Перемагай.", "Кодуй щодня.", "Подорожуй світом."),
                0,
                "Гасло DESH: «Твій світ. Твоє місце».",
            ),
            Question(
                "Які захоплення назвав творець?",
                ("Кулінарія, шахи та вітрильний спорт", "Бізнес, програмування та мотоцикли", "Мистецтво, танці та походи", "Музика, кіно та кулінарія"),
                1,
                "Творець розповів про інтерес до бізнесу, програмування та мотоциклів.",
            ),
            Question(
                "Які ігри творець назвав улюбленими?",
                ("Dota і Rust", "Counter-Strike і Brawl Stars", "Minecraft і Roblox", "Лише Cyberpunk"),
                0,
                "Серед улюблених ігор були названі Dota і Rust.",
            ),
        ),
        "pl": (
            Question(
                "Jakie jest motto DESH?",
                ("Twój świat. Twoje miejsce.", "Ucz się szybko. Wygrywaj.", "Koduj codziennie.", "Podróżuj po świecie."),
                0,
                "Motto DESH brzmi: „Twój świat. Twoje miejsce”.",
            ),
            Question(
                "Jakie zainteresowania wymienił twórca?",
                ("Gotowanie, szachy i żeglarstwo", "Biznes, programowanie i motocykle", "Sztuka, taniec i wędrówki", "Muzyka, filmy i gotowanie"),
                1,
                "Twórca wspomniał o biznesie, programowaniu i motocyklach.",
            ),
            Question(
                "Jakie gry twórca wymienił jako ulubione?",
                ("Dota i Rust", "Counter-Strike i Brawl Stars", "Minecraft i Roblox", "Tylko Cyberpunk"),
                0,
                "Wśród ulubionych gier wymieniono Dotę i Rust.",
            ),
        ),
    },
}


def quiz_labels(language: str) -> dict[str, str]:
    return QUIZ_LABELS.get(language, QUIZ_LABELS["en"])


def questions_for(quiz_id: str, language: str) -> tuple[Question, ...]:
    return QUIZZES[quiz_id].get(language, QUIZZES[quiz_id]["en"])
