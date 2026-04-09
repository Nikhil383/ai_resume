from utils.scorer import score_resume

def test_score():
    assert score_resume("Python ML", "Python ML engineer") > 50