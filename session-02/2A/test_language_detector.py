import unittest

from language_detector import analyse_language_mix, detect_language_mix


class LanguageDetectorTests(unittest.TestCase):
    def test_pidgin_grammar_and_vocabulary(self):
        examples = (
            "The boy di lie",
            "I don tire",
            "Country wey die people di role",
            "Na so our country de nor",
            "How wuna dey?",
            "A throwe salute ooh Ambassador cam good with your fine Tori work",
            "Unku di man and small tin I trowey salute",
        )
        for text in examples:
            with self.subTest(text=text):
                self.assertEqual(detect_language_mix(text)[0], "Mostly Pidgin")

    def test_french_pidgin_mixed(self):
        text = "Le service na so so wahala, I don tire"
        self.assertEqual(detect_language_mix(text)[0], "Mixed")

    def test_english_pidgin_mixed(self):
        text = "I think we need a better solution. Na so we dey see am."
        self.assertEqual(detect_language_mix(text)[0], "Mixed")

    def test_pidgin_dominates_english_greetings(self):
        text = "Onku di man and small thing I trowey salute. Thank wuna plenty."
        self.assertEqual(detect_language_mix(text)[0], "Mostly Pidgin")

    def test_french(self):
        text = "Bonjour à tous, merci beaucoup pour votre soutien"
        self.assertEqual(detect_language_mix(text)[0], "Mostly French")

    def test_english(self):
        text = "The application is very good and works well"
        self.assertEqual(detect_language_mix(text)[0], "Mostly English")

    def test_short_ambiguous_uses_four_groups(self):
        self.assertIn(detect_language_mix("Nice one")[0],
                      {"Mostly English", "Mostly French", "Mostly Pidgin", "Mixed"})

    def test_pidgin_evidence(self):
        result = analyse_language_mix(
            "A throwe salute ooh Ambassador cam good with your fine Tori work"
        )
        self.assertEqual(result["label"], "Mostly Pidgin")
        self.assertTrue(result["pidgin_evidence"])


if __name__ == "__main__":
    unittest.main()
