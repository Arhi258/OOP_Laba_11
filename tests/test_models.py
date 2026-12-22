#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.common.models import Seller, SellerCollection, format_sellers


def test_add_and_list() -> None:
    collection = SellerCollection()
    seller = Seller("Анна", "Продажи", 5)

    collection.add(seller)

    assert collection.all() == [seller]


def test_filter_excludes_equal_experience() -> None:
    collection = SellerCollection(
        [Seller("Анна", "Продажи", 5), Seller("Иван", "Касса", 6)]
    )

    assert collection.filter_by_experience(5) == [Seller("Иван", "Касса", 6)]


def test_all_returns_copy() -> None:
    collection = SellerCollection([Seller("Анна", "Продажи", 5)])

    collection.all().clear()

    assert len(collection.all()) == 1


def test_empty_collection_format() -> None:
    assert format_sellers([]) == "Продавцы не найдены."


@pytest.mark.parametrize(
    ("name", "department", "experience"),
    [("", "Продажи", 1), ("Анна", " ", 1), ("Анна", "Продажи", -1)],
)
def test_invalid_seller(name: str, department: str, experience: int) -> None:
    with pytest.raises(ValueError):
        Seller(name, department, experience)


def test_invalid_filter() -> None:
    with pytest.raises(ValueError):
        SellerCollection().filter_by_experience(-1)