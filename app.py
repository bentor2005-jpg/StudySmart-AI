from pathlib import Path
import hashlib
import streamlit as st
from engine import summarize, keywords, answer_question, make_quiz

st.set_page_config(page_title='StudySmart AI', page_icon='📚', layout='wide')
st.title('📚 StudySmart AI')
st.caption('Turn your notes into a study guide using natural language processing.')
if 'notes' not in st.session_state:
    st.session_state.notes = ''
if st.button('Load sample biology notes'):
    st.session_state.notes = Path(__file__).with_name('sample_notes.txt').read_text()
notes = st.text_area('Paste your study notes', key='notes', height=220, max_chars=30000)
if not notes.strip():
    st.info('Paste notes or load the sample to get started.')
    st.stop()
try:
    terms = keywords(notes)
except ValueError as exc:
    st.warning(str(exc))
    st.stop()
key = hashlib.sha256(notes.encode()).hexdigest()[:12]
a,b,c,d = st.tabs(['Summary','Key concepts','Practice quiz','Ask a question'])
with a:
    count = st.slider('Maximum summary sentences', 1, 8, 3)
    for sentence in summarize(notes, count):
        st.markdown('- '+sentence)
with b:
    st.write(', '.join(terms))
with c:
    questions = make_quiz(notes)
    if not questions:
        st.info('Add more detailed notes to generate quiz questions.')
    else:
        with st.form('quiz_'+key):
            selections = [st.radio(q['prompt'], q['options'], index=None, key=f'{key}_{i}') for i,q in enumerate(questions)]
            submitted = st.form_submit_button('Check answers')
        if submitted:
            score = sum(s == q['answer'] for s,q in zip(selections,questions))
            st.metric('Quiz score', f'{score}/{len(questions)}')
            for i,(s,q) in enumerate(zip(selections,questions),1):
                st.write(f"{i}. {'Correct' if s == q['answer'] else 'Correct answer: '+q['answer']}")
with d:
    question = st.text_input('Ask about your notes', key='question_'+key)
    if question.strip():
        st.write(answer_question(notes, question))
        st.caption('Retrieves the closest matching sentence; does not generate new facts.')
st.caption('Local NLP prototype • Review generated questions and summaries for accuracy.')
