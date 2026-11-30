def stream_response(stream):
    full_response = ""

    for chunk in stream:
        content = chunk.message.content

        print(content, end="", flush=True)

        full_response += content

    return full_response