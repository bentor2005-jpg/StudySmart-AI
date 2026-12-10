import numpy as np
import re
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def analyze(notes):
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+|\n+', notes) if s.strip()]
    if not sentences:
        raise ValueError('Enter study notes first.')
    vectorizer = TfidfVectorizer(stop_words='english', token_pattern=r'(?u)\b[a-zA-Z][a-zA-Z-]+\b')
    try:
        matrix = vectorizer.fit_transform(sentences)
    except ValueError:
        raise ValueError('Enter notes containing meaningful words.') from None
    terms = vectorizer.get_feature_names_out()
    weights = matrix.mean(axis=0).A1
    keywords = [str(terms[i]) for i in weights.argsort()[::-1][:12]]
    scores = cosine_similarity(matrix, np.asarray(matrix.mean(axis=0))).ravel()
    return sentences, vectorizer, matrix, keywords, scores


def summarize(notes, count=3):
    sentences, _, _, _, scores = analyze(notes)
    chosen = sorted(scores.argsort()[::-1][:count])
    return [sentences[i] for i in chosen]


def keywords(notes):
    return analyze(notes)[3]


def answer_question(notes, question):
    sentences, vectorizer, matrix, _, _ = analyze(notes)
    scores = cosine_similarity(vectorizer.transform([question]), matrix).ravel()
    i = int(scores.argmax())
    return sentences[i] if scores[i] >= 0.12 else 'No relevant passage found. Try different wording or add more notes.'


def make_quiz(notes, count=5):
    sentences, _, _, terms, _ = analyze(notes)
    rng = random.Random(42)
    questions = []
    used = set()
    for sentence in sentences:
        if len(sentence.split()) < 5:
            continue
        candidates = [t for t in terms if t not in used and re.search(r'\b'+re.escape(t)+r'\b', sentence, re.I)]
        if not candidates:
            continue
        correct = candidates[0]
        distractors = [t for t in terms if t != correct and not re.search(r'\b'+re.escape(t)+r'\b', sentence, re.I)]
        if len(distractors) < 3:
            continue
        options = [correct] + rng.sample(distractors, 3)
        rng.shuffle(options)
        questions.append({'prompt': re.sub(r'\b'+re.escape(correct)+r'\b', '____', sentence, flags=re.I), 'options': options, 'answer': correct})
        used.add(correct)
        if len(questions) >= count:
            break
    return questions
