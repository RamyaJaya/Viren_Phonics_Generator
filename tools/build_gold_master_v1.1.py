"""
build_gold_master.py

Builds the production Gold Master worksheet.

Output:
    master/Gold_Master_v1.2.svg
"""

from pathlib import Path
from constants import (
    PAGE_WIDTH,
    PAGE_HEIGHT,
    PAGE_MARGIN_LEFT,
    PAGE_MARGIN_TOP,
    SECTION_WIDTH,
    SECTION_HEIGHT,
    SECTION_HORIZONTAL_GAP,
    SECTION_VERTICAL_GAP,
)
from svg_builder import SVGBuilder

output_dir = Path("master")
output_dir.mkdir(exist_ok=True)

output = output_dir / "Gold_Master_v1.2.svg"

def draw_four_bands(
        self,
        parent,
        section_x,
        first_band_y,
        section_width,
        trace_placeholder):

    from constants import (
        RED_BLUE,
        BLUE_BLUE,
        BLUE_RED,
        BAND_GAP,
    )

    current_y = first_band_y

    for band in range(4):

        self.draw_handwriting_band(
            parent,
            section_x,
            current_y,
            section_width
        )

        # Baseline for trace word (between the two blue lines)
        baseline = current_y + RED_BLUE + BLUE_BLUE

        self.draw_trace_placeholder(
            parent,
            section_x + 5,
            baseline,
            f"{trace_placeholder}_{band + 1}",
            placeholder=trace_placeholder
        )

        current_y += (
            RED_BLUE +
            BLUE_BLUE +
            BLUE_RED +
            BAND_GAP
        )

def draw_header(
        self,
        parent,
        section_x,
        section_y,
        picture_placeholder,
        word_placeholder):

    from constants import (
        IMAGE_LEFT,
        IMAGE_TOP,
        IMAGE_WIDTH,
        IMAGE_HEIGHT,
        WORD_GAP,
    )

    # Picture position
    picture_x = section_x + IMAGE_LEFT
    picture_y = section_y + IMAGE_TOP

    self.draw_picture_placeholder(
        parent,
        picture_x,
        picture_y,
        IMAGE_WIDTH,
        IMAGE_HEIGHT,
        picture_placeholder
    )

    # Word position
    word_x = picture_x + IMAGE_WIDTH + WORD_GAP

    # Vertically centered relative to picture.
    # (SVG text uses the baseline, so this is an approximation we'll fine-tune later.)
    word_y = picture_y + IMAGE_HEIGHT / 2 + 3

    self.draw_word_placeholder(
        parent,
        word_x,
        word_y,
        word_placeholder,
        word_placeholder
    )

def get_section_positions():

    return [

        (
            PAGE_MARGIN_LEFT,
            PAGE_MARGIN_TOP
        ),

        (
            PAGE_MARGIN_LEFT + SECTION_WIDTH + SECTION_HORIZONTAL_GAP,
            PAGE_MARGIN_TOP
        ),

        (
            PAGE_MARGIN_LEFT,
            PAGE_MARGIN_TOP + SECTION_HEIGHT + SECTION_VERTICAL_GAP
        ),

        (
            PAGE_MARGIN_LEFT + SECTION_WIDTH + SECTION_HORIZONTAL_GAP,
            PAGE_MARGIN_TOP + SECTION_HEIGHT + SECTION_VERTICAL_GAP
        )

    ]

def draw_complete_section(
        self,
        parent,
        section_x,
        section_y,
        section_width,
        section_height,
        picture_placeholder,
        word_placeholder,
        trace_placeholder):

    from constants import (
        IMAGE_TOP,
        IMAGE_HEIGHT,
    )

    # Create section group
    section = self.draw_section(
        parent,
        section_x,
        section_y,
        section_width,
        section_height,
        section_id=word_placeholder
    )

    # Draw picture + word
    self.draw_header(
        section,
        section_x,
        section_y,
        picture_placeholder,
        word_placeholder
    )

    # First handwriting band starts
    # 10 mm below the bottom of the picture
    first_band_y = (
        section_y +
        IMAGE_TOP +
        IMAGE_HEIGHT +
        10
    )

    self.draw_four_bands(
        section,
        section_x,
        first_band_y,
        section_width,
        trace_placeholder
    )

def build():

    builder = SVGBuilder(
        PAGE_WIDTH,
        PAGE_HEIGHT
    )

    page = builder.add_group("page")

    section_positions = get_section_positions()

    for index, (x, y) in enumerate(section_positions, start=1):

        builder.draw_complete_section(

            parent=page,

            section_x=x,
            section_y=y,

            section_width=SECTION_WIDTH,
            section_height=SECTION_HEIGHT,

            picture_placeholder=f"IMAGE{index}",
            word_placeholder=f"{{WORD{index}}}",
            trace_placeholder=f"{{TRACE{index}}}"

        )

    output = Path("master") / "Gold_Master_v1.2.svg"

    builder.save(output)

    print(f"Created {output}")


if __name__ == "__main__":
    build()
