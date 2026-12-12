import os

LETTER = """Dear friend,

I heard, and I'm glad you told me instead of sitting alone refreshing that chart. Yes, it stings. No, it does not make you foolish. Everyone honest in crypto has a first mistake; yours just stopped being a story other people tell.

Keep one lesson: only risk what you can truly afford to lose, and decide when you'll walk away before you buy, while you're calm. In the moment, hope shouts and judgment whispers — a plan written early protects you from both.

You paid a little tuition for wisdom some buy much later, at far higher prices. Rest, eat something, let the shame cool. Then come back slower, smaller, and kinder to yourself.

I'm still in your corner, always.

— Me
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)

if __name__ == "__main__":
    main()
