#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Самостоятельно изучить работу с пакетом click для построения интерфейса
# командной строки. Для варианта задания 1 реализовать CLI с использованием
# click. Вариант 5: хранение данных о продавцах: имя, отдел, стаж; добавление,
# вывод всех продавцов, поиск сотрудников со стажем более N лет и сохранение
# данных в JSON.

import json
from pathlib import Path

import click

from tasks.common.models import Seller, SellerCollection, format_sellers
from tasks.common.storage import JsonStorage


def read_collection(path: Path) -> SellerCollection:
    if not path.exists():
        return SellerCollection()

    return JsonStorage(path).load()


@click.group()
@click.option(
    "--file",
    "file_path",
    type=click.Path(path_type=Path),
    default=Path("sellers.json"),
    show_default=True,
    help="Файл рабочей коллекции.",
)
@click.pass_context
def cli(ctx: click.Context, file_path: Path) -> None:
    """Учёт продавцов."""
    ctx.obj = file_path


@cli.command()
@click.option("--name", required=True, help="Имя продавца.")
@click.option("--department", required=True, help="Отдел.")
@click.option(
    "--experience",
    required=True,
    type=click.IntRange(min=0),
    help="Стаж в годах.",
)
@click.pass_obj
def add(file_path: Path, name: str, department: str, experience: int) -> None:
    """Добавить продавца."""
    try:
        collection = read_collection(file_path)
        collection.add(Seller(name, department, experience))
        JsonStorage(file_path).save(collection)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        raise click.ClickException(str(error)) from error

    click.echo("Продавец добавлен.")


@cli.command("list")
@click.pass_obj
def list_sellers(file_path: Path) -> None:
    """Вывести всех продавцов."""
    try:
        collection = read_collection(file_path)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        raise click.ClickException(str(error)) from error

    click.echo(format_sellers(collection.all()))


@cli.command("filter")
@click.option(
    "--years",
    required=True,
    type=click.IntRange(min=0),
    help="Вывести продавцов со стажем более указанного.",
)
@click.pass_obj
def filter_sellers(file_path: Path, years: int) -> None:
    """Выбрать продавцов по стажу."""
    try:
        collection = read_collection(file_path)
        sellers = collection.filter_by_experience(years)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        raise click.ClickException(str(error)) from error

    click.echo(format_sellers(sellers))


@cli.command("load")
@click.option(
    "--path",
    "source",
    required=True,
    type=click.Path(path_type=Path),
    help="Файл JSON для загрузки.",
)
@click.pass_obj
def load_collection(file_path: Path, source: Path) -> None:
    """Загрузить коллекцию в рабочий файл."""
    try:
        collection = JsonStorage(source).load()
        JsonStorage(file_path).save(collection)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        raise click.ClickException(str(error)) from error

    click.echo("Коллекция загружена.")


@cli.command("save")
@click.option(
    "--path",
    "destination",
    required=True,
    type=click.Path(path_type=Path),
    help="Файл JSON для сохранения.",
)
@click.pass_obj
def save_collection(file_path: Path, destination: Path) -> None:
    """Сохранить копию коллекции."""
    try:
        collection = read_collection(file_path)
        JsonStorage(destination).save(collection)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        raise click.ClickException(str(error)) from error

    click.echo("Коллекция сохранена.")


def main() -> None:
    cli()


if __name__ == "__main__":
    main()