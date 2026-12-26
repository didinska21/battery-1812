"""Write the competition entry to /output/entry.txt (stdlib only)."""
import os

ENTRY = (
    "12% is my resignation: the other 88% funded your flashlight, hotspot and 3 a.m. doomscrolling. "
    "Severance: one charger, flashlight included."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
