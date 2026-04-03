#!/usr/bin/env python3
"""lorem - Placeholder text generator.

Generate Lorem Ipsum, Hipster Ipsum, Corporate Ipsum, or random text.

Usage:
    lorem                              # 1 paragraph of Lorem Ipsum
    lorem -p 3                         # 3 paragraphs
    lorem -w 50                        # 50 words
    lorem -s 5                         # 5 sentences
    lorem --style hipster -p 2         # hipster ipsum
    lorem --style corporate -s 3       # corporate buzzwords
    lorem --style pirate -p 1          # pirate ipsum
"""
import argparse
import random
import sys

LOREM_WORDS = (
    "lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor "
    "incididunt ut labore et dolore magna aliqua enim ad minim veniam quis nostrud "
    "exercitation ullamco laboris nisi aliquip ex ea commodo consequat duis aute "
    "irure in reprehenderit voluptate velit esse cillum fugiat nulla pariatur "
    "excepteur sint occaecat cupidatat non proident sunt culpa qui officia deserunt "
    "mollit anim id est laborum porta nibh venenatis cras mattis blandit turpis "
    "cursus vitae congue mauris rhoncus aenean vel facilisis volutpat lacinia "
    "egestas integer feugiat scelerisque varius morbi enim nunc faucibus interdum "
    "posuere semper risus viverra adipiscing diam donec massa sapien pellentesque "
    "habitant tristique senectus netus malesuada fames ac pretium vulputate dignissim "
    "suspendisse ultrices gravida dictum fusce placerat orci tortor condimentum lacus"
).split()

HIPSTER_WORDS = (
    "artisan craft sustainable organic vegan gluten-free kombucha avocado toast "
    "aesthetic vinyl record plaid flannel fixie bicycle cold-brew oat-milk matcha "
    "sourdough fermented locally-sourced farm-to-table microbrewery gastropub "
    "minimalist curated authentic handcrafted bespoke vintage retro thrifted "
    "upcycled reclaimed ethically-made small-batch single-origin fair-trade "
    "plant-based adaptogenic probiotic mindful intentional holistic wellness "
    "meditation breathwork journaling gratitude manifesting vibration frequency "
    "alignment chakra crystal sage smudge ceremony ritual practice flow state "
    "consciousness awakening transformation growth journey process healing space "
    "community gathering collective movement revolution sustainable slow living"
).split()

CORPORATE_WORDS = (
    "synergy leverage paradigm shift disrupt innovation ecosystem scalable agile "
    "blockchain AI-driven data-driven cloud-native microservices DevOps pipeline "
    "stakeholder alignment KPI metrics deliverables bandwidth capacity throughput "
    "holistic strategic tactical operational transformative cutting-edge bleeding-edge "
    "mission-critical enterprise-grade production-ready future-proof best-in-class "
    "world-class industry-leading market-leading customer-centric user-centric "
    "value proposition competitive advantage core competency thought leadership "
    "deep dive action items low-hanging fruit move the needle circle back double-click "
    "unpack drill down take offline table this parking lot reach out touch base "
    "sync up align on level-set net-net bottom-line top-line runway burn rate "
    "pivot iterate sprint retrospective standup backlog roadmap milestone OKR"
).split()

PIRATE_WORDS = (
    "arrr matey ahoy treasure plunder booty doubloons galleon schooner brigantine "
    "captain crew deck mast sail anchor port starboard bow stern plank walk "
    "cutlass sword cannon broadside jolly roger skull crossbones parrot peg-leg "
    "eyepatch hook rum grog tavern island cove bay harbor reef shipwreck storm "
    "kraken leviathan mermaid siren compass map chart voyage expedition pillage "
    "raid loot swashbuckle buccaneer privateer corsair seafarer landlubber bilge "
    "scallywag scurvy barnacle seadog shipmate quartermaster first-mate bosun "
    "mutiny marooned castaway horizon sunset dawn tide current wind sail away"
).split()

STYLES = {
    "lorem": LOREM_WORDS,
    "hipster": HIPSTER_WORDS,
    "corporate": CORPORATE_WORDS,
    "pirate": PIRATE_WORDS,
}


def gen_sentence(words: list[str], min_w=5, max_w=15) -> str:
    n = random.randint(min_w, max_w)
    sentence = " ".join(random.choice(words) for _ in range(n))
    return sentence[0].upper() + sentence[1:] + "."


def gen_paragraph(words: list[str], min_s=3, max_s=7) -> str:
    n = random.randint(min_s, max_s)
    return " ".join(gen_sentence(words) for _ in range(n))


def gen_words(words: list[str], count: int) -> str:
    result = []
    while len(result) < count:
        result.append(random.choice(words))
    return " ".join(result[:count])


def main():
    parser = argparse.ArgumentParser(description="Placeholder text generator")
    parser.add_argument("-p", "--paragraphs", type=int, help="Number of paragraphs")
    parser.add_argument("-s", "--sentences", type=int, help="Number of sentences")
    parser.add_argument("-w", "--words", type=int, help="Number of words")
    parser.add_argument("--style", choices=list(STYLES.keys()), default="lorem")
    parser.add_argument("--seed", type=int, help="Random seed for reproducibility")
    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    words = STYLES[args.style]

    if args.words:
        print(gen_words(words, args.words))
    elif args.sentences:
        print(" ".join(gen_sentence(words) for _ in range(args.sentences)))
    else:
        count = args.paragraphs or 1
        paragraphs = [gen_paragraph(words) for _ in range(count)]
        print("\n\n".join(paragraphs))


if __name__ == "__main__":
    main()
