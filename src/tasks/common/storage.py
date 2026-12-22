#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
from dataclasses import asdict
from pathlib import Path
from typing import Any

from tasks.common.models import Seller, SellerCollection


class JsonStorage:
    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> SellerCollection:
        with self.path.open("r", encoding="utf-8") as file:
            data: Any = json.load(file)

        if not isinstance(data, list):
            raise ValueError("JSON должен содержать список продавцов")

        sellers: list[Seller] = []

        for item in data:
            if not isinstance(item, dict):
                raise ValueError("Каждая запись должна быть объектом JSON")

            try:
                seller = Seller(**item)
            except TypeError as error:
                raise ValueError("Некорректные поля продавца в JSON") from error

            sellers.append(seller)

        return SellerCollection(sellers)

    def save(self, collection: SellerCollection) -> None:
        data = [asdict(seller) for seller in collection.all()]

        with self.path.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
            file.write("\n")
