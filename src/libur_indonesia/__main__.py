"""Command line interface: ``python -m libur_indonesia``."""

from __future__ import annotations

import argparse
from datetime import date

from . import Holiday, holidays, next_holiday


def _format(holiday: Holiday) -> str:
    return f"{holiday.date.isoformat()}  {holiday.type}  {holiday.name}"


def main(argv: list[str] | None = None, *, today: date | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="libur-indonesia",
        description="List Indonesian national holidays and cuti bersama.",
    )
    parser.add_argument(
        "year",
        nargs="?",
        type=int,
        help="list all holidays in this year, e.g. 2026",
    )
    parser.add_argument(
        "--no-cuti",
        action="store_true",
        help="libur nasional only, without cuti bersama",
    )
    parser.add_argument(
        "--next",
        action="store_true",
        help="show the next holiday after today",
    )
    args = parser.parse_args(argv)
    include_cuti_bersama = not args.no_cuti

    if args.next:
        if args.year is not None:
            parser.error("give either a year or --next, not both")
        holiday = next_holiday(after=today, include_cuti_bersama=include_cuti_bersama)
        if holiday is None:
            print("No later holiday in the available data.")
        else:
            print(_format(holiday))
        return 0

    if args.year is None:
        parser.error("give a year (e.g. 2026) or --next")

    try:
        found = holidays(args.year, include_cuti_bersama=include_cuti_bersama)
    except ValueError as exc:
        parser.error(str(exc))
    for holiday in found:
        print(_format(holiday))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
