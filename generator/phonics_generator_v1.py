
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
from pathlib import Path
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)
from tools.constants import *



MASTER = (
    Path(__file__).resolve().parent.parent
    / "master"
    / "Gold_Master_v1.2.svg"
)

import copy
import xml.etree.ElementTree as ET

SVG_NS = "http://www.w3.org/2000/svg"


def replace_picture_placeholder(root, placeholder_id, image_svg_path):

    # --------------------------------------------------
    # Find placeholder rectangle
    # --------------------------------------------------

    placeholder = None

    for elem in root.iter():
        if elem.attrib.get("id") == placeholder_id:
            placeholder = elem
            break

    if placeholder is None:
        raise Exception(f"{placeholder_id} not found")

    x = float(placeholder.attrib["x"])
    y = float(placeholder.attrib["y"])
    width = float(placeholder.attrib["width"])
    height = float(placeholder.attrib["height"])

    # --------------------------------------------------
    # Find parent
    # --------------------------------------------------

    parent = None
    index = None

    for elem in root.iter():
        children = list(elem)

        if placeholder in children:
            parent = elem
            index = children.index(placeholder)
            break

    if parent is None:
        raise Exception("Parent not found")

    # --------------------------------------------------
    # Load SVG image
    # --------------------------------------------------

    image_tree = ET.parse(image_svg_path)
    image_root = image_tree.getroot()

    viewbox = image_root.attrib.get("viewBox")

    if viewbox:

        _, _, vb_width, vb_height = map(float, viewbox.split())

    else:

        vb_width = float(image_root.attrib["width"])
        vb_height = float(image_root.attrib["height"])

    # --------------------------------------------------
    # Compute scale
    # --------------------------------------------------

    scale = min(
        width / vb_width,
        height / vb_height
    )

    scaled_width = vb_width * scale
    scaled_height = vb_height * scale

    offset_x = (width - scaled_width) / 2
    offset_y = (height - scaled_height) / 2

    # --------------------------------------------------
    # Create translated group
    # --------------------------------------------------

    group = ET.Element(
        f"{{{SVG_NS}}}g",
        {
            "transform":
                f"translate({x + offset_x},{y + offset_y}) "
                f"scale({scale})"
        }
    )

    # --------------------------------------------------
    # Copy artwork
    # --------------------------------------------------

    for child in image_root:

        group.append(copy.deepcopy(child))

    # --------------------------------------------------
    # Replace placeholder
    # --------------------------------------------------

    parent.remove(placeholder)
    parent.insert(index, group)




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

    def placeholder_id(self, name):

        return f"{{{name}}}"


    def insert_words(self, svg, words):

        for i, word in enumerate(words, start=1):
    
            svg = svg.replace(
                f"{{WORD{i}}}",
                word
            )

        return svg

    def insert_trace_letters(self, root, words):
    
        for word_index, word in enumerate(words, start=1):
    
            for row in range(1, 5):
    
                for letter_index in range(1, 6):
    
                    target_id = f"{{TRACE{word_index}_{row}_{letter_index}}}"
    
                    if letter_index <= len(word):
                        letter = word[letter_index - 1]
                    else:
                        letter = ""
    
                    for elem in root.iter():
    
                        if (
                            elem.tag.endswith("text")
                            and elem.attrib.get("id") == target_id
                        ):
    
                            elem.text = letter
    
                            # Default style
                            elem.set("font-size", str(NORMAL_FONT_SIZE))
    
                            original_y = float(elem.get("y"))
    
                            if letter in ASCENDERS:
                                elem.set("font-size", str(ASCENDER_FONT_SIZE))
                                elem.set("y", str(original_y + ASCENDER_Y_OFFSET))
    
                            elif letter in DESCENDERS:
                                elem.set("font-size", str(DESCENDER_FONT_SIZE))
                                elem.set("y", str(original_y + DESCENDER_Y_OFFSET))
    
                            elif letter in DOT_LETTERS:
                                elem.set("font-size", str(DOT_FONT_SIZE))
                                elem.set("y", str(original_y + DOT_Y_OFFSET))
    
                            else:
                                elem.set("y", str(original_y + NORMAL_Y_OFFSET))
    
                            break

    def generate(
            self,
            words,
            output="worksheet.svg"):

        words = self.validate(words)

        tree = ET.parse(self.master)
        root = tree.getroot()
        svg = ET.tostring(root, encoding="unicode")

        svg = self.insert_words(svg, words)

        root = ET.fromstring(svg)
        self.insert_trace_letters(root, words)

        for i, word in enumerate(words, start=1):
            print(f"Processing IMAGE{i} ({word})")

            replace_picture_placeholder(
                root,
                f"IMAGE{i}",
                Path("assets") / f"{word}.svg"
            )

        tree._setroot(root)
        tree.write(output, encoding="utf-8", xml_declaration=True)

        print(f"Created {output}")


if __name__ == "__main__":

    generator = PhonicsGenerator()

    generator.generate(
        [
            "can",
            "pan",
            "fan",
            "van"
        ],
        "AN-can-pan-fan-van-1.svg"
    )
