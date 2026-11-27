from app.main import ask_llm


def test_llm_connection():

    response = ask_llm("Reply with the word OK.")

    assert isinstance(response, str)

    assert len(response) > 0