import os

LETTER = """Hey,

I heard. You copied the address right, picked the wrong network, and watched it leave anyway. That hollow feeling? I know it. I once stared at my screen hoping the chain would change its mind. It didn't.

The one thing that stayed with me: slow is not scared. Before I send anything now, I read the network and the first and last characters out loud, like checking I've locked the door. Thirty boring seconds. That's the whole lesson.

This cost you money, not your worth, and not your future here. You're someone who can learn this; most people just quit and call the whole thing a scam.

I'm here. When you're ready, we'll do the next small send together, slowly.

Your friend"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
