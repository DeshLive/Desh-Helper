import unittest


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
        )
        buttons = [button for row in menu.inline_keyboard for button in row]
        urls = {button.url for button in buttons if button.url}
        self.assertEqual(
            urls,
            {
                "https://t.me/desh_contact",
                "https://desh-website.netlify.app",
            },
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


if __name__ == "__main__":
    unittest.main()
