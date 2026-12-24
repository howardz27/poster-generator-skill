#!/usr/bin/env python3
"""Check poster.md for unsupported dates, times and layout instructions before rendering."""

import argparse
import re
import sys
import unicodedata
from pathlib import Path

QUOTED = re.compile(r'“([^”\n]+)”|"([^"\n]+)"')

# Keep a complete date together. A permitted greeting year must never authorize
# a made-up event date, nor should digits from unrelated fields count as one.
MONTH = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|"
         r"Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)")
DAY = r"(?:0?[1-9]|[12]\d|3[01])"
MERIDIEM = r"[ap]\.?m\.?(?![a-z])"
TEMPORAL = re.compile(
    r"(?P<date>(?<!\d)(?:19|20)\d{2}[./年-]\d{1,2}[./月-]\d{1,2}日?(?!\d)"
    rf"|(?<![\d.$¥€£])(?:0?[1-9]|1[0-2])[./月-]{DAY}(?:日|号)?(?![\da-z%元])"
    rf"|\b{MONTH}\.?\s+{DAY}(?:st|nd|rd|th)?(?!\d)|(?<!\d){DAY}\s+{MONTH}\b)"
    r"|(?P<year>(?<!\d)(?:19|20)\d{2}(?!\d))"
    rf"|(?P<clock>(?<!\d)(?:[01]?\d|2[0-3])"
    rf"(?::[0-5]\d(?:\s*{MERIDIEM})?|\s*{MERIDIEM}|[点時时](?:半|\d{{1,2}}分?)?)(?!\d))"
    r"|(?P<weekday>(?:周|星期|礼拜)[一二三四五六日天]|\b(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\b)",
    re.I,
)

NO_EXTRA_YEAR = re.compile(
    r"(?:不要?|禁止|无需|别)(?:额外|再)?(?:印|加|写|显示|出现|标注)?年份|无年份|只(?:印|写|保留)|"
    r"无字|no year|without (?:a |the )?year|only (?:print|use)|no text", re.I
)

# These are instructions to typeset a field, even if the planner never quoted
# a value. Avoid interpreting scene descriptions (光影、时间流逝) as copy.
TIME_SLOT = re.compile(
    r"(?P<date>日期|年月日|档期|\b(?:release |event )?date\b)"
    r"|(?P<year>年份|年款|(?<!new )\byear\b)"
    r"|(?P<weekday>星期|\bweekday\b)"
    r"|(?P<clock>时刻表|开场时间|入场时间|时间戳|\b(?:start|show|opening) time\b)"
    r"|(?P<schedule>(?:时间|时刻|场次)(?!线|轴|流逝)(?=[^，。；\n]{0,10}(?:信息|地点|栏|条|字|行|排|齐|置|标注|加重|放大|突出|[：:]))"
    r"|(?:标注|印上|写上|预留|放置|加重|排入?|加入)(?:活动)?时间(?!轴|线)"
    r"|\btime (?:slot|label|line|stamp|field)\b|\b(?:add|print|reserve|place) (?:the )?time\b)", re.I,
)
# Exempt explicit prohibitions, not unrelated typography like 无衬线体 or 特别加重.
NEGATED_FIELD = re.compile(
    r"(?:无|不要|无需|省略|去掉|删除|避免|禁止|(?:不(?:要|得)?|无需|勿|别)(?:自行|额外)?"
    r"(?:补写|添加|出现|显示|预留|保留|绘制|标注|印|写|加|排|放))"
    r"(?:任何|额外|多余|其他|的){0,3}(?:日期|时间|年份|年款|星期|时刻|场次|落款|[、和或及与])+"
    r"|\b(?:no|without|omit|do not (?:add|print|include))\s+(?:(?:a|any|extra|release|event|date|time|year|or|and)\b\s*)+",
    re.I,
)


def visible_items(prompt):
    return [value.strip() for pair in QUOTED.findall(prompt) for value in pair if value.strip()]


def temporal_facts(value, *, scene=False):
    for match in TEMPORAL.finditer(unicodedata.normalize("NFKC", value)):
        key = match[0].casefold()
        # Layout prose uses ratios, decimal scales and line ranges (9:16, 1.5倍, 2-3行).
        if scene and (key == "9:16" or re.fullmatch(r"\d{1,2}[./-]\d{1,2}", key)):
            prefix = match.string[max(0, match.start() - 16):match.start()]
            if not re.search(r"(?:印上|写上|标注|时间|场次|开场|落款|上映|print|stamp)\s*[:：]?\s*$", prefix, re.I):
                continue
        if match.lastgroup == "date":
            key = re.sub(r"[./年月-]", "-", key).rstrip("日号")
            key = re.sub(r"\b0(?=\d)", "", key)
        elif match.lastgroup == "clock":
            key = re.sub(r"^0(?=\d)", "", re.sub(r"[\s.]", "", key))
        yield match.lastgroup, key


def check_timing(prompt, source, celebration_year=None):
    """Return a correction for the planner, or None if no mismatch was detected."""
    items = visible_items(prompt)
    allowed = set(temporal_facts(source))
    if celebration_year and not NO_EXTRA_YEAR.search(source):
        allowed.add(("year", str(celebration_year)))
    visible = {fact for item in items for fact in temporal_facts(item)}
    directions = QUOTED.sub(" ", prompt)
    unexpected = (visible | set(temporal_facts(directions, scene=True))) - allowed
    if unexpected:
        values = ", ".join(value for _, value in sorted(unexpected))
        return f"Unsupported date or time ({values}). Remove it or restore the supplied wording."

    fields = {kind for kind, _ in visible}
    if any(kind == "date" and re.match(r"\d{4}-", value) for kind, value in visible):
        fields.add("year")
    if fields - {"year"}:
        fields.add("schedule")
    for slot in TIME_SLOT.finditer(NEGATED_FIELD.sub(" ", directions)):
        if slot.lastgroup not in fields:
            return (f"Remove the unsupported layout instruction for {slot[0]}. "
                    "Omit the entire field from the scene and typography. Do not supply a placeholder or invent copy.")
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Original brief")
    parser.add_argument("prompt", type=Path, help="Final poster.md")
    parser.add_argument("--retained-copy", type=Path, action="append", default=[],
                        help="File with text to preserve from a content reference. Repeat for multiple images.")
    parser.add_argument("--celebration-year", type=int,
                        help="Four-digit greeting year approved under the New Year or Spring Festival rules")
    args = parser.parse_args()
    if args.celebration_year is not None and not 1000 <= args.celebration_year <= 9999:
        parser.error("Expected a four-digit celebration year.")
    try:
        source = "\n".join(path.read_text(encoding="utf-8") for path in [args.source, *args.retained_copy])
        prompt = args.prompt.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    if not source.strip() or not prompt.strip():
        parser.error("The source and prompt must both contain text.")
    problem = check_timing(prompt, source, args.celebration_year)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    print("No unsupported timing detected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
