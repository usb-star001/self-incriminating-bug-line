import os

# One self-incriminating bug-report subject line, written deterministically.
LINE = "App erased all 47 of my exam drafts in one tap — I was just fixing one typo with 'Discard all drafts'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
