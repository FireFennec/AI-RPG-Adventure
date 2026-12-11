import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import overload
from collections.abc import Mapping, Sequence


@overload
def load_json(
    path: Path,
    default: dict[str, object]
) -> dict[str, object]: ...


@overload
def load_json(
    path: Path,
    default: list[object]
) -> list[object]: ...


def load_json(
    path: Path,
    default: dict[str, object] | list[object]
) -> dict[str, object] | list[object]:
    try:
        with path.open("r", encoding="utf-8") as read_file:
            data: object = json.load(read_file)

    except FileNotFoundError:
        return default

    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise ValueError(f"Invalid JSON file: {path}") from error

    except OSError as error:
        raise OSError(f"Unable to read file: {path}") from error

    if isinstance(default, dict) and isinstance(data, dict):
        return data

    if isinstance(default, list) and isinstance(data, list):
        return data

    raise ValueError(f"Unexpected data type in file: {path}")


def save_json(
    path: Path,
    data: Mapping[str, object] | Sequence[object]
) -> None:
    temp_path: Path | None = None

    try:
        with NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            suffix=".tmp",
            delete=False
        ) as temp_file:
            temp_path = Path(temp_file.name)

            json.dump(
                data,
                temp_file,
                indent=4,
                ensure_ascii=False
            )

        temp_path.replace(path)

    except OSError as error:
        raise OSError(f"Unable to save file: {path}") from error

    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)