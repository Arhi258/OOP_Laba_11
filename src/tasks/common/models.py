#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from dataclasses import dataclass, field


@dataclass
class Seller:
    name: str
    department: str
    experience: int

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Имя продавца не должно быть пустым")
        if not isinstance(self.department, str) or not self.department.strip():
            raise ValueError("Название отдела не должно быть пустым")
        if type(self.experience) is not int or self.experience < 0:
            raise ValueError("Стаж должен быть неотрицательным целым числом")

        self.name = self.name.strip()
        self.department = self.department.strip()


@dataclass
class SellerCollection:
    sellers: list[Seller] = field(default_factory=list)

    def add(self, seller: Seller) -> None:
        self.sellers.append(seller)

    def all(self) -> list[Seller]:
        return self.sellers.copy()

    def filter_by_experience(self, years: int) -> list[Seller]:
        if type(years) is not int or years < 0:
            raise ValueError("Стаж для поиска должен быть неотрицательным")

        return [seller for seller in self.sellers if seller.experience > years]


def format_sellers(sellers: list[Seller]) -> str:
    if not sellers:
        return "Продавцы не найдены."

    return "\n".join(
        f"Имя: {seller.name}; отдел: {seller.department}; "
        f"стаж: {seller.experience} лет"
        for seller in sellers
    )
