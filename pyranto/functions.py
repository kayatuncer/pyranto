from pathlib import Path
from tokenize import NAME, generate_tokens, untokenize
from typing import Literal, overload

from .languages import MAPPINGS, LangNotFound, Translations, read_descriptor


def runpyr(file: str | Path, lang: str) -> None:
    keywords, _ = load_localization(lang, "run")
    code = translate(file, keywords)
    namespace = {"__name__": "__main__", "__file__": str(file)}
    exec(compile(code, str(file), "exec"), namespace)


def printpyr(file: str | Path, lang: str) -> None:
    keywords = load_localization(lang, "print")
    code = translate(file, keywords)
    print(code)


def reverse_print(file: str | Path, lang: str) -> None:
    keywords = load_localization(lang, "reverse")
    code = translate(file, keywords)
    print(code)


@overload
def load_localization(lang: str, mode: Literal["run"]) -> tuple[Translations, Translations]: ...


@overload
def load_localization(lang: str, mode: Literal["print", "reverse"]) -> Translations: ...


def load_localization(lang: str, mode: str) -> Translations | tuple[Translations, Translations]:
    if not lang.isidentifier():
        raise LangNotFound(f"Invalid language code: {lang}")
    try:
        reverse, errors = read_descriptor(MAPPINGS / f"keywords_{lang}.txt")
    except FileNotFoundError:
        raise LangNotFound(f"Language not found: {lang}") from None
    if mode == "reverse":
        return reverse
    keywords = {translated: original for original, translated in reverse.items()}
    if mode == "run":
        return keywords, errors
    return keywords


def translate(file: str | Path, keywords: Translations) -> str:
    tokens: list[tuple[int, str]] = []
    with open(file) as f:
        for token in generate_tokens(f.readline):
            value = token.string
            if token.type == NAME:
                value = keywords.get(value, value)
            tokens.append((token.type, value))

    return untokenize(tokens)
