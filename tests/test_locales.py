import unittest


from desh_bot.keyboards import main_menu
from desh_bot.locales import LOCALES, section_prompt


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


if __name__ == "__main__":
    unittest.main()
