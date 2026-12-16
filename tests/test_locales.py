import unittest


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

    def test_safety_prompt_uses_selected_language_and_scope(self):
        prompt = section_prompt("space", "ru")
        self.assertIn("Русский", prompt)
        self.assertIn("not a doctor", prompt)
        self.assertIn("trusted adult", prompt)


if __name__ == "__main__":
    unittest.main()
