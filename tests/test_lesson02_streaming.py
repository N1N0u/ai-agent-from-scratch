from lesson02_streaming_utils import stream_response
from types import SimpleNamespace


def test_stream_response():
    stream = [
        SimpleNamespace(
            message=SimpleNamespace(content="Hello ")
        ),
        SimpleNamespace(
            message=SimpleNamespace(content="World!")
        )
    ]

    result = stream_response(stream)

    assert result == "Hello World!"