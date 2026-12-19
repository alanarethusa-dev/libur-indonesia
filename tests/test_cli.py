from datetime import date

import pytest

from libur_indonesia.__main__ import main


def test_list_year(capsys):
    assert main(["2026"]) == 0
    out = capsys.readouterr().out
    assert "2026-08-17  libur_nasional  Proklamasi Kemerdekaan" in out
    assert "2026-12-24  cuti_bersama" in out


def test_list_year_no_cuti(capsys):
    assert main(["2026", "--no-cuti"]) == 0
    out = capsys.readouterr().out
    assert "2026-08-17  libur_nasional  Proklamasi Kemerdekaan" in out
    assert "cuti_bersama" not in out


def test_next(capsys):
    assert main(["--next"], today=date(2026, 12, 23)) == 0
    out = capsys.readouterr().out
    assert out.startswith("2026-12-24  cuti_bersama")


def test_next_no_cuti(capsys):
    assert main(["--next", "--no-cuti"], today=date(2026, 12, 23)) == 0
    out = capsys.readouterr().out
    assert out.startswith("2026-12-25  libur_nasional")


def test_unknown_year(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["1999"])
    assert excinfo.value.code == 2
    assert "No data for 1999" in capsys.readouterr().err


def test_year_and_next_conflict():
    with pytest.raises(SystemExit) as excinfo:
        main(["2026", "--next"])
    assert excinfo.value.code == 2


def test_no_arguments():
    with pytest.raises(SystemExit) as excinfo:
        main([])
    assert excinfo.value.code == 2
