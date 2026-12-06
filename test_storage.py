from pathlib import Path
from tempfile import TemporaryDirectory
from storage.json_storage import load_json, save_json


with TemporaryDirectory() as directory:
    path = Path(directory) / "test.json"

    # Test missing file
    assert load_json(path, {}) == {}
    assert load_json(path, []) == []
    print("Missing file: OK")

    # Test dictionary
    save_json(path, {"gold": 100})
    assert load_json(path, {}) == {"gold": 100}
    print("Dictionary: OK")

    # Test list
    save_json(path, ["sword", "shield"])
    assert load_json(path, []) == ["sword", "shield"]
    print("List: OK")

    # Test invalid data type
    try:
        load_json(path, {})
    except ValueError:
        print("Invalid data type: OK")
    else:
        raise AssertionError("Expected ValueError")

    # Test corrupted JSON
    path.write_text("{invalid json", encoding="utf-8")

    try:
        load_json(path, {})
    except ValueError:
        print("Corrupted JSON: OK")
    else:
        raise AssertionError("Expected ValueError")

    # Test failed write
    save_json(path, {"gold": 100})

    try:
        save_json(path, {"invalid": object()})
    except TypeError:
        assert load_json(path, {}) == {"gold": 100}
        print("Atomic write protection: OK")
    else:
        raise AssertionError("Expected TypeError")

    # Test temporary file cleanup
    assert not list(Path(directory).glob("*.tmp"))
    print("Temporary file cleanup: OK")

print("All tests passed!")