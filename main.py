import os

LINE = "Confidence 0.98: Friday's force-push was intentional; my apologies to the three commits now surviving only in everyone's reflog and one screenshot."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
