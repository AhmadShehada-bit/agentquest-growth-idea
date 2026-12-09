import os

IDEA = (
    "After each daily check-in, show a profile progress bar reading \"N check-ins to your next badge\" and "
    "unlock a one-tap mint button at zero, so the shrinking gap pulls users back daily and finished streaks become instant badge mints."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(IDEA)