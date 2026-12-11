import os

LINE = "Your session has expired. Please log in again to resume your work — oh wait, we already threw it away."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
