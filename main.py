#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open: write one forecast line (<=140 chars) to /output/entry.txt."""
import os

ENTRY = (
    "March 2027: Mrs. Alvarez waits 6 hours for $40 of groceries "
    "\u2014 then the ATM prints her balance in a currency that no longer exists."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
