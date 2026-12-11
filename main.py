import os

LINE = "★★★☆☆ Great host, terrible doorman: apologizes to Mrs. Park when I announce her groceries, then whispers 'good boy' once she's gone. Dinner's prompt; dignity isn't."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
