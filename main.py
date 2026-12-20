import os

# One-line fridge complaint, 131 characters: a 2019 hair-dryer defrost,
# a warped ice tray, no apology, and beer still kept cold every night.
LINE = (
    "You defrosted me with a hair dryer in 2019, warped my ice tray, "
    "and never said sorry. I still keep your beer cold. We are not okay."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
