import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from generator import is_valid, parse

GOOD = {"question": "What is the unit of stress?",
        "options": ["N/m2", "N", "m", "kg"],
        "correct_index": 0,
        "explanation": "Stress is force per unit area."}

def test_valid_question_passes():
    assert is_valid(GOOD)

def test_wrong_option_count_fails():
    bad = {**GOOD, "options": ["a", "b", "c"]}
    assert not is_valid(bad)

def test_bad_correct_index_fails():
    assert not is_valid({**GOOD, "correct_index": 7})

def test_long_question_fails():
    assert not is_valid({**GOOD, "question": "x" * 301})

def test_parse_strips_code_fences():
    text = '```json\n[{"question":"Q?","options":["a","b","c","d"],' \
           '"correct_index":1,"explanation":"e"}]\n```'
    assert len(parse(text)) == 1