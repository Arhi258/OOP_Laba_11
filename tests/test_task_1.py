#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
from pathlib import Path

import pytest

from tasks.task_1.main import main


def test_argparse_workflow(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    data = tmp_path / "data.json"
    copy = tmp_path / "copy.json"

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "app",
            "--file",
            str(data),
            "add",
            "--name",
            "Анна",
            "--department",
            "Продажи",
            "--experience",
            "6",
        ],
    )
    main()
    assert "добавлен" in capsys.readouterr().out

    monkeypatch.setattr(
        sys, "argv", ["app", "--file", str(data), "filter", "--years", "5"]
    )
    main()
    assert "Анна" in capsys.readouterr().out

    monkeypatch.setattr(
        sys, "argv", ["app", "--file", str(data), "save", "--path", str(copy)]
    )
    main()
    assert copy.exists()

    data.unlink()
    monkeypatch.setattr(
        sys, "argv", ["app", "--file", str(data), "load", "--path", str(copy)]
    )
    main()

    monkeypatch.setattr(sys, "argv", ["app", "--file", str(data), "list"])
    main()
    assert "Анна" in capsys.readouterr().out


def test_argparse_rejects_negative_experience(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "app",
            "add",
            "--name",
            "Анна",
            "--department",
            "Продажи",
            "--experience",
            "-1",
        ],
    )

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 2