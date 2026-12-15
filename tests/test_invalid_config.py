from pathlib import Path
import pytest


def test_invalid_config(tmp_path):
    config_file = tmp_path / "missing_config.json"

    with pytest.raises(FileNotFoundError):
        config_file.read_text(encoding="utf-8")


def test_malformed_config(tmp_path):
    config_file = tmp_path / "config.json"

    config_file.write_text(
        '{"name": "test", invalid}',
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        import json
        json.loads(config_file.read_text(encoding="utf-8"))