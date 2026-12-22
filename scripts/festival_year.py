#!/usr/bin/env python3
"""Resolve the celebration year for a poster. Python 3.8+, no network required."""

import argparse
import json
from datetime import date, timedelta


# First day of the first lunar month, MMDD. Hong Kong Observatory calendar:
# https://www.hko.gov.hk/en/gts/time/conversion.htm
FIRST_YEAR = 2020
FIRST_DAYS = (
    "0125", "0212", "0201", "0122", "0210",  # 2020–24
    "0129", "0217", "0206", "0126", "0213",  # 2025–29
    "0203", "0123", "0211", "0131", "0219",  # 2030–34
    "0208", "0128", "0215", "0204", "0124",  # 2035–39
    "0212", "0201", "0122", "0210", "0130",  # 2040–44
    "0217", "0206", "0126", "0214", "0202",  # 2045–49
    "0123",                                  # 2050
)
ANIMALS = "鼠牛虎兔龙蛇马羊猴鸡狗猪"


def spring_year(today):
    """Keep the current campaign through the Lantern Festival (lunar day 15)."""
    if today.month == 1:
        return today.year
    if today.month > 3 or (today.month == 3 and today.day > 6):
        return today.year + 1
    index = today.year - FIRST_YEAR
    if not 0 <= index < len(FIRST_DAYS):
        raise ValueError("Check the lunar calendar for this date and supply --year.")
    md = FIRST_DAYS[index]
    first = date(today.year, int(md[:2]), int(md[2:]))
    return today.year if today <= first + timedelta(days=14) else today.year + 1


def resolve(festival, today, year=None, zodiac=None):
    """year always denotes the year being welcomed, never the date of the party."""
    if year is not None and not 1000 <= year <= 9999:
        raise ValueError("Expected a four-digit celebration year.")
    if festival == "new-year":
        if zodiac is not None:
            raise ValueError("Zodiac resolution is only for Spring Festival.")
        if year is None:
            year = today.year if (today.month, today.day) <= (1, 3) else today.year + 1
        return {"year": year}
    if festival != "spring-festival":
        raise ValueError("Unknown festival.")
    if zodiac is not None and zodiac not in tuple(ANIMALS):
        raise ValueError("Expected one Chinese zodiac character.")
    if year is None and zodiac:
        # A recurring zodiac alone does not specify a unique calendar year.
        return {"year": None, "zodiac": zodiac}
    if year is None:
        year = spring_year(today)
    animal = ANIMALS[(year - 2020) % 12]
    if zodiac and zodiac != animal:
        raise ValueError(f"Conflicting brief: {year} is {animal}年, not {zodiac}年. Confirm with the user.")
    return {"year": year, "zodiac": animal}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("festival", choices=("new-year", "spring-festival"))
    parser.add_argument("--today", type=date.fromisoformat, default=date.today(),
                        help="Local planning date YYYY-MM-DD (defaults to host date)")
    parser.add_argument("--year", type=int, help="Explicit target celebration year")
    parser.add_argument("--zodiac", choices=tuple(ANIMALS), help="Explicit zodiac animal")
    args = parser.parse_args()
    try:
        result = resolve(args.festival, args.today, args.year, args.zodiac)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
