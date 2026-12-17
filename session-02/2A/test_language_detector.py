import unittest

from language_detector import analyse_language_mix, detect_language_mix


class LanguageDetectorTests(unittest.TestCase):
    def test_pidgin_grammar(self):
        examples = (
            "The boy di lie",
            "I don tire",
            "Country wey die people di role",
            "Na so our country de nor",
            "How wuna dey?",
        )
        for text in examples:
            with self.subTest(text=text):
                self.assertEqual(detect_language_mix(text)[0], "Mostly Pidgin")

    def test_french_pidgin_mixed(self):
        text = "Le service na so so wahala, I don tire"
        self.assertEqual(detect_language_mix(text)[0], "Mixed")

    def test_french(self):
        text = "Bonjour à tous, merci beaucoup pour votre soutien"
        self.assertEqual(detect_language_mix(text)[0], "Mostly French")

    def test_english(self):
        text = "The application is very good and works well"
        self.assertEqual(detect_language_mix(text)[0], "Mostly English")

    def test_short_ambiguous(self):
        self.assertEqual(detect_language_mix("Nice one")[0], "Needs review")

    def test_pidgin_evidence(self):
        result = analyse_language_mix(
            "A throwe salute ooh Ambassador cam good with your fine Tori work"
        )
        self.assertIn(result["label"], {"Mostly Pidgin", "Mixed"})
        self.assertTrue(result["pidgin_evidence"])


if __name__ == "__main__":
    unittest.main()
