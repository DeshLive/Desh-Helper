import os
import unittest
from unittest.mock import patch

from desh_bot.config import Settings
from desh_bot.feedback import FEEDBACK_TEXT, feedback_text
from desh_bot.keyboards import main_menu, question_options, quiz_menu
from desh_bot.locales import LOCALES, section_prompt
from desh_bot.quizzes import QUIZ_LABELS, QUIZZES, questions_for


class LocaleTests(unittest.TestCase):
    def test_starting_languages_have_the_same_sections(self):
        expected = {
            "assistant",
            "education",
            "relationships",
            "space",
            "tools",
            "translator",
        }
        self.assertEqual(set(LOCALES), {"en", "ru", "uk", "pl"})
        self.assertTrue(
            all(set(locale.sections) == expected for locale in LOCALES.values())
        )
        self.assertTrue(
            all(
                set(locale.section_descriptions) == expected
                for locale in LOCALES.values()
            )
        )

    def test_safety_prompt_uses_selected_language_and_scope(self):
        prompt = section_prompt("space", "ru")
        self.assertIn("Русский", prompt)
        self.assertIn("not a doctor", prompt)
        self.assertIn("trusted adult", prompt)

    def test_menu_links_to_creator_and_website(self):
        menu = main_menu(
            LOCALES["ru"],
            "https://t.me/desh_contact",
            "https://desh-website.netlify.app",
            "https://desh-mini-app.netlify.app",
        )
        buttons = [button for row in menu.inline_keyboard for button in row]
        urls = {button.url for button in buttons if button.url}
        callback_data = {
            button.callback_data for button in buttons if button.callback_data
        }
        self.assertEqual(
            urls,
            {
                "https://t.me/desh_contact",
                "https://desh-website.netlify.app",
            },
        )
        self.assertIn("feedback:start", callback_data)
        mini_app_buttons = [button for button in buttons if button.web_app]
        self.assertEqual(len(mini_app_buttons), 1)
        self.assertEqual(
            mini_app_buttons[0].web_app.url,
            "https://desh-mini-app.netlify.app",
        )

    def test_quizzes_are_complete_and_answers_are_valid(self):
        self.assertEqual(set(QUIZZES), {"math", "geography", "english", "desh"})
        for quiz_id, translations in QUIZZES.items():
            self.assertEqual(set(translations), set(LOCALES))
            for language in LOCALES:
                questions = questions_for(quiz_id, language)
                self.assertGreaterEqual(len(questions), 2)
                for question in questions:
                    self.assertGreaterEqual(question.answer, 0)
                    self.assertLess(question.answer, len(question.options))
                    self.assertTrue(question.prompt)
                    self.assertTrue(question.explanation)
        self.assertEqual(set(QUIZ_LABELS), set(LOCALES))
        self.assertEqual(set(FEEDBACK_TEXT), set(LOCALES))
        self.assertTrue(
            all("prompt" in feedback_text(language) for language in LOCALES)
        )
        for language in LOCALES:
            category_buttons = [
                button
                for row in quiz_menu(language).inline_keyboard
                for button in row
            ]
            self.assertEqual(len(category_buttons), 4)
            self.assertTrue(
                all(len(button.callback_data) <= 64 for button in category_buttons)
            )
            for quiz_id in QUIZZES:
                options = question_options(
                    quiz_id,
                    0,
                    questions_for(quiz_id, language)[0].options,
                )
                self.assertTrue(
                    all(
                        len(button.callback_data) <= 64
                        for row in options.inline_keyboard
                        for button in row
                    )
                )

    def test_public_desh_quiz_avoids_private_identity_questions(self):
        for questions in QUIZZES["desh"].values():
            prompts = " ".join(question.prompt.lower() for question in questions)
            self.assertNotIn("birthday", prompts)
            self.assertNotIn("girlfriend", prompts)
            self.assertNotIn("sister", prompts)

    def test_creator_id_is_optional_and_validated(self):
        with patch.dict(os.environ, {"BOT_TOKEN": "test-token"}, clear=True):
            self.assertIsNone(Settings.from_env().creator_telegram_id)
        with patch.dict(
            os.environ,
            {"BOT_TOKEN": "test-token", "CREATOR_TELEGRAM_ID": "123456"},
            clear=True,
        ):
            self.assertEqual(Settings.from_env().creator_telegram_id, 123456)
        with patch.dict(
            os.environ,
            {"BOT_TOKEN": "test-token", "CREATOR_TELEGRAM_ID": "not-an-id"},
            clear=True,
        ):
            with self.assertRaisesRegex(RuntimeError, "CREATOR_TELEGRAM_ID"):
                Settings.from_env()

    def test_mini_app_url_must_use_https(self):
        with patch.dict(
            os.environ,
            {"BOT_TOKEN": "test-token", "WEBAPP_URL": "http://example.test"},
            clear=True,
        ):
            with self.assertRaisesRegex(RuntimeError, "WEBAPP_URL"):
                Settings.from_env()
        with patch.dict(
            os.environ,
            {"BOT_TOKEN": "test-token", "WEBAPP_URL": "https://example.test"},
            clear=True,
        ):
            self.assertEqual(
                Settings.from_env().webapp_url,
                "https://example.test",
            )

    def test_supabase_credentials_must_be_https_and_configured_together(self):
        with patch.dict(
            os.environ,
            {"BOT_TOKEN": "test-token", "SUPABASE_URL": "https://db.example.test"},
            clear=True,
        ):
            with self.assertRaisesRegex(RuntimeError, "configured together"):
                Settings.from_env()
        with patch.dict(
            os.environ,
            {
                "BOT_TOKEN": "test-token",
                "SUPABASE_URL": "http://db.example.test",
                "SUPABASE_SERVICE_ROLE_KEY": "test-key",
            },
            clear=True,
        ):
            with self.assertRaisesRegex(RuntimeError, "SUPABASE_URL"):
                Settings.from_env()
        with patch.dict(
            os.environ,
            {
                "BOT_TOKEN": "test-token",
                "SUPABASE_URL": "https://db.example.test/",
                "SUPABASE_SERVICE_ROLE_KEY": "test-key",
            },
            clear=True,
        ):
            settings = Settings.from_env()
            self.assertEqual(settings.supabase_url, "https://db.example.test")
            self.assertEqual(settings.supabase_service_role_key, "test-key")

    def test_supabase_credentials_are_optional_for_existing_bot_setup(self):
        with patch.dict(os.environ, {"BOT_TOKEN": "test-token"}, clear=True):
            settings = Settings.from_env()
            self.assertEqual(settings.supabase_url, "")
            self.assertEqual(settings.supabase_service_role_key, "")


if __name__ == "__main__":
    unittest.main()
