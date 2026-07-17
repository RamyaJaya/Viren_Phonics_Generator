"""
svg_builder.py

Low-level SVG helper library for Viren Phonics Generator.

Version: 1.3
"""

import xml.etree.ElementTree as ET


SVG_NS = "http://www.w3.org/2000/svg"

ET.register_namespace("", SVG_NS)
from constants import *

class SVGBuilder:

    def __init__(self, width_mm, height_mm):

        self.root = ET.Element(
            "{" + SVG_NS + "}svg",
            {
                "width": f"{width_mm}mm",
                "height": f"{height_mm}mm",
                "viewBox": f"0 0 {width_mm} {height_mm}",
                "version": "1.1"
            }
        )

    ###########################################################
    # Layout Helpers
    ###########################################################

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

        word_x = picture_x + IMAGE_WIDTH + WORD_GAP

        word_y = picture_y + IMAGE_HEIGHT / 2 + 3

        self.draw_word_placeholder(
            parent,
            word_x,
            word_y,
            word_placeholder,
            word_placeholder
        )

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


            baseline = current_y + RED_BLUE + BLUE_BLUE


            if band == 0 or band ==2:
                self.draw_trace_placeholder(
                parent,
                section_x + 5,
                baseline,
                f"{trace_placeholder}_{band + 1}",
                )

            current_y += (
                RED_BLUE +
                BLUE_BLUE +
                BLUE_RED +
                BAND_GAP
            )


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

        section = self.draw_section(
            parent,
            section_x,
            section_y,
            section_width,
            section_height,
            section_id=word_placeholder
        )

        self.draw_header(
            section,
            section_x,
            section_y,
            picture_placeholder,
            word_placeholder
        )

        from constants import (
            IMAGE_TOP,
            IMAGE_HEIGHT,
            RED_BLUE,
            BLUE_BLUE,
            BLUE_RED,
            BAND_GAP,
            SECTION_BOTTOM_PADDING,
        )

        # Total height occupied by the four handwriting bands
        bands_height = (
            4 * (RED_BLUE + BLUE_BLUE + BLUE_RED) +
            3 * BAND_GAP
        )

        # Position the handwriting bands so the last
        # red line finishes SECTION_BOTTOM_PADDING above
        # the section border.
        first_band_y = (
            section_y +
            section_height -
            SECTION_BOTTOM_PADDING -
            bands_height -
            15
        )


        self.draw_four_bands(
            section,
            section_x,
            first_band_y,
            section_width,
            trace_placeholder
        )



    ###########################################################
    # Generic Elements
    ###########################################################

    def add_group(
            self,
            group_id,
            parent=None):

        if parent is None:
            parent = self.root

        return ET.SubElement(
            parent,
            "g",
            {
                "id": group_id
            }
        )

    def rectangle(
            self,
            parent,
            x,
            y,
            width,
            height,
            stroke="black",
            fill="none",
            stroke_width=0.5,
            rect_id=None):

        attrib = {
            "x": str(x),
            "y": str(y),
            "width": str(width),
            "height": str(height),
            "stroke": stroke,
            "fill": fill,
            "stroke-width": str(stroke_width)
        }

        if rect_id:
            attrib["id"] = rect_id

        return ET.SubElement(parent, "rect", attrib)

    def line(
            self,
            parent,
            x1,
            y1,
            x2,
            y2,
            color,
            width=0.3,
            line_id=None):

        attrib = {
            "x1": str(x1),
            "y1": str(y1),
            "x2": str(x2),
            "y2": str(y2),
            "stroke": color,
            "stroke-width": str(width)
        }

        if line_id:
            attrib["id"] = line_id

        return ET.SubElement(parent, "line", attrib)

    def text(
            self,
            parent,
            x,
            y,
            value,
            font_family,
            font_size,
            anchor="start",
            text_id=None,
            fill="#000000",
            stroke=None,
            stroke_width=None):

        attrib = {
            "x": str(x),
            "y": str(y),
            "font-family": font_family,
            "font-size": str(font_size),
            "text-anchor": anchor,
            "fill": fill
        }

        if stroke:
            attrib["stroke"] = stroke
            attrib["stroke-width"] = str(stroke_width)
            attrib["stroke-linejoin"] = "round"
            attrib["stroke-linecap"] = "round"
            attrib["paint-order"] = "stroke"

        if text_id:
            attrib["id"] = text_id

        t = ET.SubElement(parent, "text", attrib)
        t.text = value

        return t

    ###########################################################
    # Worksheet Helpers
    ###########################################################

    def draw_section(
            self,
            parent,
            x,
            y,
            width,
            height,
            section_id):

        g = ET.SubElement(
            parent,
            "g",
            {
                "id": section_id
            }
        )

        self.rectangle(
            g,
            x,
            y,
            width,
            height,
            stroke="black",
            fill="white",
            stroke_width=0.4
        )

        return g

    def draw_picture_placeholder(
            self,
            parent,
            x,
            y,
            width,
            height,
            picture_id):

        self.rectangle(
            parent,
            x,
            y,
            width,
            height,
            stroke="#888888",
            fill="none",
            stroke_width=0.3,
            rect_id=picture_id
        )

    def draw_word_placeholder(
            self,
            parent,
            x,
            y,
            placeholder,
            word_id,
            font_size=8):

        self.text(
            parent,
            x,
            y,
            placeholder,
            font_family="Andika Viren",
            font_size=font_size,
            anchor="start",
            text_id=word_id,
            fill=WORD_COLOR
        )

    def draw_handwriting_band(
            self,
            parent,
            x,
            y,
            width):

        RED = "#d32f2f"
        BLUE = "#1976d2"

        self.line(parent, x, y, width + x, y, RED)

        self.line(parent, x, y + 5, width + x, y + 5, BLUE)

        self.line(parent, x, y + 10, width + x, y + 10, BLUE)

        self.line(parent, x, y + 15, width + x, y + 15, RED)

    def draw_trace_placeholder(
            self,
            parent,
            x,
            baseline,
            trace_id):

        LETTER_SPACING = 6.5

        for i in range(5):

            base = trace_id.replace("{", "").replace("}", "")

            placeholder = f"{{{base}_{i + 1}}}"
            
            self.text(
                parent,
                x + (i * LETTER_SPACING),
                baseline,
                "",                 # <-- Empty text
                font_family="Andika Viren",
                font_size=8.5,
                anchor="start",
                text_id=placeholder,
                fill="none",
                stroke="#666666",
                stroke_width=0.35
            )


    ###########################################################
    # Save
    ###########################################################

    def save(self, filename):

        tree = ET.ElementTree(self.root)

        tree.write(
            filename,
            encoding="utf-8",
            xml_declaration=True
        )
