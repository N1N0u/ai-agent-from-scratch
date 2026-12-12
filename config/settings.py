import os

APP_NAME = "AI Agent From Scratch"


def get_int_setting(name: str, default: int) -> int:
    value = os.getenv(name, str(default))

    try:
        return int(value)
    except ValueError:
        raise ValueError(
            f"Invalid configuration: {name} must be an integer. Received: {value}"
        )


def get_float_setting(name: str, default: float) -> float:
    value = os.getenv(name, str(default))

    try:
        return float(value)
    except ValueError:
        raise ValueError(
            f"Invalid configuration: {name} must be a number. Received: {value}"
        )


MODEL = os.getenv("MODEL", "qwen2.5:7b")

TEMPERATURE = get_float_setting("TEMPERATURE", 0)

MAX_TOKENS = get_int_setting("MAX_TOKENS", 150)


if not 0 <= TEMPERATURE <= 2:
    raise ValueError("TEMPERATURE must be between 0 and 2")

if MAX_TOKENS <= 0:
    raise ValueError("MAX_TOKENS must be greater than 0")