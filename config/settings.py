import os

APP_NAME = "AI Agent From Scratch"

MODEL = os.getenv("MODEL", "qwen2.5:7b")

TEMPERATURE = float(os.getenv("TEMPERATURE", "0"))

MAX_TOKENS = int(os.getenv("MAX_TOKENS", "150"))