import random


def generate_random_story() -> str:
    adjectives = ["brave", "curious", "gentle", "swift", "mysterious"]
    nouns = ["star", "river", "lantern", "forest", "clock"]
    verbs = ["glides", "whispers", "dances", "shines", "wanders"]

    return (
        f"A {random.choice(adjectives)} {random.choice(nouns)} "
        f"{random.choice(verbs)} through the night."
    )


if __name__ == "__main__":
    print(generate_random_story())
