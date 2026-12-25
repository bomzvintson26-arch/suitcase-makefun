import os

LINE = "I came home sunburned and smiling, still guarding one damp swimsuit and a seashell that refuses to stop whispering."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
