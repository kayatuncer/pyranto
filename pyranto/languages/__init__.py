"""Read the sectioned translation descriptors in keyword_mappings."""

from pathlib import Path

Translations = dict[str, str]
MAPPINGS: Path = Path(__file__).resolve().parents[1] / "keyword_mappings"


class LangNotFound(LookupError):
    """Pyranto has no descriptor for the requested language."""


def read_descriptor(path: str | Path) -> tuple[Translations, Translations]:
    """Return Python-to-localized names and exception translations."""
    translations: Translations = {}
    errors: Translations = {}
    seen: dict[str, tuple[str, int]] = {}
    section: str | None = None
    with open(path, encoding="utf-8") as descriptor:
        for number, line in enumerate(descriptor, 1):
            line = line.strip()
            if not line:
                section = None
                continue
            if section is None:
                section = line
                continue

            fields = line.split()
            if len(fields) != 2:
                raise ValueError(f"{path}:{number}: expected a name and translation")
            name = fields[0].removesuffix("()")
            translation = fields[1].removesuffix("*").removesuffix("()")
            previous, first = seen.setdefault(name, (translation, number))
            if translation != previous:
                raise ValueError(
                    f"{path}:{number}: {name} maps to {translation}, "
                    f"but line {first} maps it to {previous}"
                )
            if translation != "SKIP":
                target = errors if section == "exceptions" else translations
                target[name] = translation

    if not seen:
        raise ValueError(f"{path}: no translation entries")
    return translations, errors
