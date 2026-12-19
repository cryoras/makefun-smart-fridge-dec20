import os

# The fridge reports to the family chat, so the premise (2 AM, fourth opening) lands first.
# Judgment comes from the ice maker, the one fridge sound everyone recognizes at night.
# The whispered quote is saved for the final words so the punchline hits like a chat message.
ENTRY = 'Fridge report, 2 AM: fourth opening, and the ice maker just whispered, "not you again".'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
