import unittest
from pathlib import Path
from engine import summarize, keywords, make_quiz, answer_question

NOTES = Path(__file__).with_name('sample_notes.txt').read_text()
class EngineTests(unittest.TestCase):
    def test_summary(self):
        self.assertEqual(len(summarize(NOTES)), 3)
    def test_keywords(self):
        self.assertTrue(keywords(NOTES))
    def test_quiz(self):
        quiz = make_quiz(NOTES)
        self.assertEqual(len(quiz), 5)
        for q in quiz:
            self.assertIn(q['answer'], q['options'])
            self.assertEqual(len(set(q['options'])), 4)
    def test_retrieval(self):
        self.assertIn('Mitochondria', answer_question(NOTES, 'What are mitochondria?'))
    def test_unrelated(self):
        self.assertIn('No relevant', answer_question(NOTES, 'football stadium'))
    def test_empty(self):
        with self.assertRaises(ValueError): summarize('')
if __name__ == '__main__': unittest.main()
