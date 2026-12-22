#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Во всех предложенных задачах требуется разработать полноценное консольное
# приложение для управления коллекцией однотипных объектов. Использовать
# dataclass для сущности и контейнера, argparse с подкомандами для добавления,
# вывода, выборки, загрузки и сохранения. Для JSON использовать модуль json;
# отделить работу с файлами от фильтрации и вывода.
# Вариант 5: разработать CLI для хранения данных о продавцах: имя, отдел,
# стаж. Позволить добавлять сотрудников, выводить всех, находить тех, кто
# работает более N лет, сохранять данные в JSON.

import argparse
import json
from pathlib import Path

from tasks.common.models import Seller, SellerCollection, format_sellers
from tasks.common.storage import JsonStorage


def non_negative_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("Ожидается целое число") from error

    if number < 0:
        raise argparse.ArgumentTypeError("Число не должно быть отрицательным")

    return number


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Учёт продавцов")
    parser.add_argument(
        "--file",
        type=Path,
        default=Path("sellers.json"),
        help="Файл рабочей коллекции",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add_parser = commands.add_parser("add", help="Добавить продавца")
    add_parser.add_argument("--name", required=True, help="Имя продавца")
    add_parser.add_argument("--department", required=True, help="Отдел")
    add_parser.add_argument(
        "--experience",
        required=True,
        type=non_negative_int,
        help="Стаж в годах",
    )

    commands.add_parser("list", help="Вывести всех продавцов")

    filter_parser = commands.add_parser("filter", help="Выбрать по стажу")
    filter_parser.add_argument(
        "--years",
        required=True,
        type=non_negative_int,
        help="Вывести продавцов со стажем более указанного",
    )

    load_parser = commands.add_parser("load", help="Загрузить коллекцию")
    load_parser.add_argument("--path", required=True, type=Path, help="Файл JSON")

    save_parser = commands.add_parser("save", help="Сохранить копию коллекции")
    save_parser.add_argument("--path", required=True, type=Path, help="Файл JSON")

    return parser


def main() -> None:
    parser = create_parser()
    args = parser.parse_args()
    storage = JsonStorage(args.file)

    try:
        if args.command == "load":
            collection = JsonStorage(args.path).load()
            storage.save(collection)
            print("Коллекция загружена.")
            return

        if args.file.exists():
            collection = storage.load()
        else:
            collection = SellerCollection()

        if args.command == "add":
            seller = Seller(args.name, args.department, args.experience)
            collection.add(seller)
            storage.save(collection)
            print("Продавец добавлен.")
        elif args.command == "list":
            print(format_sellers(collection.all()))
        elif args.command == "filter":
            print(format_sellers(collection.filter_by_experience(args.years)))
        elif args.command == "save":
            JsonStorage(args.path).save(collection)
            print("Коллекция сохранена.")
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()