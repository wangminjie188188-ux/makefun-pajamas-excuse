import os
os.makedirs("/output", exist_ok=True)
line = "I'm not lazy, I'm just dressed for the job I actually have: professional napper, remote division."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
