#!/usr/bin/env python3
"""Read the four chained values from outBd.db and print the CTF flag."""
from __future__ import annotations

import argparse
import pathlib
import sqlite3


def get_value(db: sqlite3.Connection, column: str, row_id: int) -> str:
    # Column names are chosen from a fixed allow-list, not user input.
    if column not in {"column1", "column2", "column3", "column4"}:
        raise ValueError(f"Unexpected column name: {column}")
    result = db.execute(
        f'SELECT "{column}" FROM random_table WHERE idCol = ?', (row_id,)
    ).fetchone()
    if result is None or result[0] is None:
        raise ValueError(f"No value in {column} at idCol={row_id}")
    return str(result[0])


def solve(db_path: pathlib.Path) -> str:
    with sqlite3.connect(db_path) as db:
        integrity = db.execute("PRAGMA integrity_check").fetchone()[0]
        if integrity != "ok":
            raise ValueError(f"Database integrity check failed: {integrity}")

        # Step 1: the hidden Russian hint explicitly specifies column1, row 90.
        part1 = get_value(db, "column1", 90)

        # The suffix of the first component is the year 2024; the chain uses
        # its final two digits (24), which select the opening-brace component.
        row2 = int(part1[-2:])
        part2 = get_value(db, "column2", row2)

        # Each later row number is the decimal ASCII code of the prior
        # component's final character.
        row3 = ord(part2[-1])
        part3 = get_value(db, "column3", row3)

        row4 = ord(part3[-1])
        part4 = get_value(db, "column4", row4)

        flag = part1 + part2 + part3 + part4
        if not (part2.startswith("{") and part4.endswith("}")):
            raise ValueError("The extracted chain does not have the expected flag braces")

        print(f"[1] column1 / row 90  -> {part1}")
        print(f"[2] column2 / row {row2}  -> {part2}")
        print(f"[3] column3 / row {row3} -> {part3}")
        print(f"[4] column4 / row {row4} -> {part4}")
        print(f"[+] FLAG: {flag}")
        return flag


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", nargs="?", type=pathlib.Path, default=pathlib.Path("outBd.db"))
    args = parser.parse_args()
    solve(args.database)


if __name__ == "__main__":
    main()
