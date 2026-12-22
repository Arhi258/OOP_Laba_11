#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path

from click.testing import CliRunner

from tasks.task_2.main import cli


def test_click_workflow(tmp_path: Path) -> None:
    runner = CliRunner()
    data = tmp_path / "data.json"
    copy = tmp_path / "copy.json"
    base = ["--file", str(data)]

    result = runner.invoke(
        cli,
        base
        + [
            "add",
            "--name",
            "Иван",
            "--department",
            "Касса",
            "--experience",
            "7",
        ],
    )
    assert result.exit_code == 0

    result = runner.invoke(cli, base + ["filter", "--years", "5"])
    assert result.exit_code == 0
    assert "Иван" in result.output

    result = runner.invoke(cli, base + ["save", "--path", str(copy)])
    assert result.exit_code == 0

    data.unlink()
    result = runner.invoke(cli, base + ["load", "--path", str(copy)])
    assert result.exit_code == 0

    result = runner.invoke(cli, base + ["list"])
    assert result.exit_code == 0
    assert "Иван" in result.output


def test_click_rejects_negative_experience() -> None:
    runner = CliRunner()

    result = runner.invoke(
        cli,
        [
            "add",
            "--name",
            "Иван",
            "--department",
            "Касса",
            "--experience",
            "-1",
        ],
    )

    assert result.exit_code != 0