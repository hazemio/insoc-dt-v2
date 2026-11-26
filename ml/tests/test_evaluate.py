from src.evaluate import evaluate


def test_perfect_prediction():
    m = evaluate([0, 1, 1, 0], [0, 1, 1, 0])
    assert m["accuracy"] == 1.0 and m["false_positive_rate"] == 0.0


def test_false_positive_rate():
    m = evaluate([0, 0, 0, 0], [1, 0, 0, 0])
    assert m["false_positive_rate"] == 0.25
