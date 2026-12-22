#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path

import pytest

from tasks.common.models import Seller, SellerCollection
from tasks.common.storage import JsonStorage


def test_save_and_load(tmp_path: Path) -> None:
    storage = JsonStorage(tmp_path / "sellers.json")
    collection = SellerCollection([Seller("Анна", "Продажи", 5)])

    storage.save(collection)
    loaded = storage.load()

    assert loaded == collection


@pytest.mark.parametrize("content", ['{}', '[{"name": "Анна"}]', '[42]'])
def test_invalid_json_structure(tmp_path: Path, content: str) -> None:
    path = tmp_path / "invalid.json"
    path.write_text(content, encoding="utf-8")

    with pytest.raises(ValueError):
        JsonStorage(path).load()