
"""
Viren Phonics Generator v1.0 (Production)

Requires:
    Gold_Master_v1.0.svg
    assets/<word>.svg   (optional for now)

Generates:
    worksheet.svg
"""

from pathlib import Path
import shutil

MASTER = "Gold_Master_v1.0.svg"


class PhonicsGenerator:

    def __init__(self, master_svg=MASTER):
        self.master = Path(master_svg)

        if not self.master.exists():
            raise FileNotFoundError(f"Cannot find {master_svg}")

    def validate(self, words):
        if len(words) != 4:
            raise ValueError("Exactly four words are required.")

        cleaned = []

        for w in words:
            w = w.strip().lower()

            if len(w) != 3:
                raise ValueError(
                    f"{w} is not a CVC word.")

            cleaned.append(w)

        return cleaned

    def load_master(self):
        return self.master.read_text(encoding="utf-8")

    def insert_words(self, svg, words):
        for i, word in enumerate(words, start=1):
            svg = svg.replace(
                "{WORD%d}" % i,
                word
            )

            svg = svg.replace(
                "{TRACE%d}" % i,
                word
            )

        return svg

    def insert_picture_placeholders(self, svg, words):
        """
        Production v1.0

        Pictures are inserted in v1.1.
        This method only validates that an SVG exists.
        """

        for word in words:

            asset = Path("assets") / f"{word}.svg"

            if not asset.exists():
                print(
                    f"Warning: {asset} not found."
                )

        return svg

    def save(self, svg, filename):
        Path(filename).write_text(
            svg,
            encoding="utf-8"
        )

    def generate(self,
                 words,
                 output="worksheet.svg"):

        words = self.validate(words)

        svg = self.load_master()

        svg = self.insert_words(
            svg,
            words
        )

        svg = self.insert_picture_placeholders(
            svg,
            words
        )

        self.save(svg, output)

        print(f"Created {output}")


if __name__ == "__main__":

    generator = PhonicsGenerator()

    generator.generate(
        [
            "cat",
            "bat",
            "hat",
            "mat"
        ],
        "AT-cat-bat-hat-mat.svg"
    )
