from app.evaluator import count_tokens, score_by_heuristic, evaluate_prompt

def test_count_tokens():
    assert count_tokens('') == 0
    assert count_tokens('hello') == 1
    assert count_tokens('hello world! this is  test') == 5

def test_score_by_heuristic_basic():
    s = score_by_heuristic('hello please thank you detailed context')
    # score should be greater than zero and reflect bonus for good words
    assert s > 0
    assert isinstance(s, float)

def test_evaluate_prompt_meta():
    r = evaluate_prompt('short prompt', {})
    assert 'tokens' in r and 'score' in r and 'meta' in r
