import os

LINE = "I carried your just-in-case shoes through three airports; you wore sandals, then left me unopened with the damp laundry."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
