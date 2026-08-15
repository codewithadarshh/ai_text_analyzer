from src.analyzer import analyze_text


def test_positive_text():
    result = analyze_text("I absolutely love this product!")

    assert result["label"] == "POSITIVE"
    assert 0 <= result["score"] <= 1


def test_negative_text():
    result = analyze_text("I hate this product!")

    assert result["label"] == "NEGATIVE"
    assert 0 <= result["score"] <= 1


def test_neutral_text():
    result = analyze_text("The product was delivered today.")

    assert "label" in result
    assert 0 <= result["score"] <= 1