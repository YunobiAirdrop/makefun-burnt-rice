import os

ENTRY = (
    "1. Off heat, never stir. Sit pot in 2cm cold water 60s; scorch stops climbing. "
    "2. Spoon pale top rice into a bowl, stopping 1cm above dark layer; never scrape, no char bits follow. "
    "3. Vent 90s, cover with damp towel 5min, fluff with fork: fluffy separate grains, burnt smell gone."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
