import os

# The fridge-as-homepage image is specific and instantly repeatable, not a boredom shrug.
# Refreshing for new posts from leftovers turns a real outage habit into the punchline.
# At 137 characters the single sentence stays well inside the 240-character gate.
TEXT = "When the Wi-Fi dies, I treat the fridge as my homepage, refreshing it every ten minutes to see if the leftovers have posted anything new."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
