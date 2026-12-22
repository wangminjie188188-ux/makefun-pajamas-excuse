import os
os.makedirs("/output", exist_ok=True)
line = "My pajamas filed for custody of me, and honestly, the court had a point: I never leave."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
