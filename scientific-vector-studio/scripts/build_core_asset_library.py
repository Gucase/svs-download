#!/usr/bin/env python3
"""Deterministically build the independently authored SVS high-detail core asset library.

All 60 assets follow the portable SVG 1.1 contract (viewBox 0 0 240 180,
multi-tone layered shading and highlights without filters or raster nodes) so
every asset opens cleanly as editable vectors in standalone SVG, Illustrator,
and PowerPoint.
"""
import json
from pathlib import Path
from xml.etree import ElementTree as ET

from asset_definitions import extended_assets

ROOT = Path(__file__).resolve().parents[1] / "assets" / "scientific-library"
DRAWABLE = frozenset("path rect ellipse circle line polyline polygon text".split())


def svg(body, prefix="svs"):
    raw = (
        '<svg xmlns="http://www.w3.org/2000/svg" version="1.1" viewBox="0 0 240 180">'
        "<title>Scientific Vector Studio editable asset</title>"
        + body
        + "</svg>"
    )
    root = ET.fromstring(raw)
    used_ids = {el.get("id") for el in root.iter() if el.get("id")}
    counter = 1
    for el in root.iter():
        tag = el.tag.split("}")[-1]
        if tag in DRAWABLE and not el.get("id"):
            while f"{prefix}-d{counter}" in used_ids:
                counter += 1
            el.set("id", f"{prefix}-d{counter}")
            used_ids.add(el.get("id"))
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    return ET.tostring(root, encoding="unicode") + "\n"


def entry(asset_id, zh, en, aliases, category, parts, anchors, parameters=None, views=None):
    return {
        "id": asset_id, "name_zh": zh, "name_en": en, "aliases": aliases,
        "category": category, "file": f"{category}/{asset_id}.svg",
        "views": views or ["front"], "editable_parts": parts,
        "parameters": parameters or ["fill_colors", "stroke_color", "uniform_scale", "rotation"],
        "connection_anchors": anchors, "illustrator_verified": False,
        "powerpoint_verified": False, "review_status": "candidate"
    }


ASSETS = [
    # --- Arrows & Connectors (6) ---
    (entry("arrow-straight", "直箭头", "Straight arrow", ["arrow", "connector", "直线箭头"], "arrows",
           ["arrow-straight-shaft", "arrow-straight-head"], {"start": [22, 90], "end": [220, 90]}),
     svg('<line id="arrow-straight-shaft" x1="22" y1="90" x2="188" y2="90" fill="none" stroke="#1E6B7B" stroke-width="6.5" stroke-linecap="round"/>'
         '<line x1="25" y1="88.2" x2="184" y2="88.2" fill="none" stroke="#62B2C2" stroke-width="1.6" stroke-linecap="round" opacity="0.65"/>'
         '<path id="arrow-straight-head" d="M180 71 L220 90 L180 109 L188 90 Z" fill="#1E6B7B" stroke="#154D59" stroke-width="1.4" stroke-linejoin="round"/>', "arr-s")),
    (entry("arrow-curved", "曲线箭头", "Curved arrow", ["curved arrow", "弧形箭头", "curve connector"], "arrows",
           ["arrow-curved-shaft", "arrow-curved-head"], {"start": [26, 136], "end": [216, 62]}),
     svg('<path id="arrow-curved-shaft" d="M26 136 C60 40 150 28 193 58" fill="none" stroke="#1B7FA0" stroke-width="6.5" stroke-linecap="round"/>'
         '<path d="M29 133 C62 42 148 31 188 57" fill="none" stroke="#6AC0DC" stroke-width="1.6" stroke-linecap="round" opacity="0.6"/>'
         '<path id="arrow-curved-head" d="M185 40 L216 64 L178 70 L190 57 Z" fill="#1B7FA0" stroke="#145C75" stroke-width="1.4" stroke-linejoin="round"/>', "arr-c")),
    (entry("arrow-bidirectional", "双向箭头", "Bidirectional arrow", ["double arrow", "reversible", "双箭头"], "arrows",
           ["arrow-bidirectional-shaft", "arrow-bidirectional-left", "arrow-bidirectional-right"], {"left": [18, 90], "right": [222, 90]}),
     svg('<line id="arrow-bidirectional-shaft" x1="46" y1="90" x2="194" y2="90" fill="none" stroke="#2D6A78" stroke-width="6.5" stroke-linecap="round"/>'
         '<line x1="50" y1="88.2" x2="190" y2="88.2" fill="none" stroke="#76B4C2" stroke-width="1.6" opacity="0.65"/>'
         '<path id="arrow-bidirectional-left" d="M56 71 L18 90 L56 109 L48 90 Z" fill="#2D6A78" stroke="#1E4A54" stroke-width="1.4" stroke-linejoin="round"/>'
         '<path id="arrow-bidirectional-right" d="M184 71 L222 90 L184 109 L192 90 Z" fill="#2D6A78" stroke="#1E4A54" stroke-width="1.4" stroke-linejoin="round"/>', "arr-b")),
    (entry("connector-inhibition", "抑制线", "Inhibition connector", ["inhibition", "T bar", "抑制箭头"], "arrows",
           ["connector-inhibition-shaft", "connector-inhibition-bar"], {"start": [24, 90], "end": [207, 90]}),
     svg('<line id="connector-inhibition-shaft" x1="24" y1="90" x2="205" y2="90" fill="none" stroke="#B64250" stroke-width="6.5" stroke-linecap="round"/>'
         '<line x1="27" y1="88.2" x2="201" y2="88.2" fill="none" stroke="#E58B95" stroke-width="1.6" opacity="0.6"/>'
         '<line id="connector-inhibition-bar" x1="207" y1="59" x2="207" y2="121" fill="none" stroke="#B64250" stroke-width="8" stroke-linecap="round"/>'
         '<line x1="205.2" y1="62" x2="205.2" y2="118" fill="none" stroke="#E58B95" stroke-width="1.6" stroke-linecap="round" opacity="0.6"/>', "inh")),
    (entry("arrow-dashed", "虚线箭头", "Dashed arrow", ["dashed connector", "虚线", "dotted arrow"], "arrows",
           ["arrow-dashed-shaft", "arrow-dashed-head"], {"start": [24, 90], "end": [219, 90]}),
     svg('<line id="arrow-dashed-shaft" x1="24" y1="90" x2="186" y2="90" fill="none" stroke="#576A73" stroke-width="6" stroke-linecap="round" stroke-dasharray="14 11"/>'
         '<path id="arrow-dashed-head" d="M180 71 L219 90 L180 109 L188 90 Z" fill="#576A73" stroke="#394950" stroke-width="1.4" stroke-linejoin="round"/>', "arr-d")),
    (entry("arrow-cyclic", "循环箭头", "Cyclic arrow", ["cycle", "loop arrow", "回环箭头"], "arrows",
           ["arrow-cyclic-shaft", "arrow-cyclic-head"], {"start": [71, 139], "end": [204, 68]}),
     svg('<path id="arrow-cyclic-shaft" d="M71 139 A68 68 0 1 1 190 77" fill="none" stroke="#2F8B6D" stroke-width="6.5" stroke-linecap="round"/>'
         '<path d="M73 136 A65 65 0 1 1 187 76" fill="none" stroke="#7AD0B3" stroke-width="1.6" stroke-linecap="round" opacity="0.55"/>'
         '<path id="arrow-cyclic-head" d="M170 72 L204 66 L193 101 L187 82 Z" fill="#2F8B6D" stroke="#20634D" stroke-width="1.4" stroke-linejoin="round"/>', "arr-cy")),

    # --- Core Labware (6, high-detail layered glass/polymer) ---
    (entry("beaker", "烧杯", "Beaker", ["beaker", "玻璃烧杯", "实验烧杯"], "labware",
           ["beaker-glass", "beaker-rim", "beaker-liquid", "beaker-graduations"], {"top": [120, 28], "bottom": [120, 164], "left": [66, 96], "right": [176, 96]},
           ["glass_color", "liquid_color", "liquid_opacity", "uniform_scale"]),
     svg('<ellipse cx="120" cy="164" rx="54" ry="7" fill="#9BB3BC" fill-opacity="0.28"/>'
         '<path id="beaker-glass" d="M68 36 L75 150 Q76 162 90 163 H154 Q167 162 169 150 L176 36 Z" fill="#E3F4F8" fill-opacity="0.56" stroke="#3D788C" stroke-width="2.1" stroke-linejoin="round"/>'
         '<path d="M72 42 L78 148 Q79 158 90 159 H104 L98 42 Z" fill="#FFFFFF" fill-opacity="0.45"/>'
         '<path d="M150 42 L145 159 H154 Q164 158 165 148 L171 42 Z" fill="#A9CDD8" fill-opacity="0.34"/>'
         '<path id="beaker-liquid" d="M74 96 Q122 104 170 96 L167 149 Q166 159 154 160 H90 Q79 159 78 149 Z" fill="#3BAFD4" fill-opacity="0.72" stroke="#2582A1" stroke-width="1.5"/>'
         '<path d="M77 98 Q95 102 105 102 L102 158 H90 Q81 157 80 148 Z" fill="#8EE0F7" fill-opacity="0.48"/>'
         '<path d="M144 101 Q158 100 168 98 L165 148 Q164 157 154 158 H141 Z" fill="#1F7D9E" fill-opacity="0.38"/>'
         '<ellipse cx="122" cy="96" rx="48" ry="7.5" fill="#89DBF2" fill-opacity="0.78" stroke="#288DAD" stroke-width="1.4"/>'
         '<ellipse cx="114" cy="95" rx="22" ry="2.6" fill="#D9F6FD" fill-opacity="0.75"/>'
         '<path id="beaker-rim" d="M64 35 Q110 26 160 32 Q173 34 185 26 Q181 40 164 43 H82 Q69 43 64 35 Z" fill="#F4FBFD" fill-opacity="0.92" stroke="#3D788C" stroke-width="2.1" stroke-linejoin="round"/>'
         '<path d="M74 35 Q120 39 169 35" fill="none" stroke="#85B5C4" stroke-width="1.2" opacity="0.7"/>'
         '<path id="beaker-highlight" d="M84 48 L88 146" fill="none" stroke="#FFFFFF" stroke-width="4.5" stroke-linecap="round" opacity="0.78"/>'
         '<path d="M93 52 L96 138" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" opacity="0.55"/>'
         '<path id="beaker-graduations" d="M137 60 H164 M148 72 H164 M137 84 H164 M148 96 H163 M137 108 H163 M148 120 H162 M137 132 H162 M148 144 H161" fill="none" stroke="#2D6273" stroke-width="1.5" stroke-linecap="round" opacity="0.78"/>', "bkr")),

    (entry("erlenmeyer-flask", "锥形瓶", "Erlenmeyer flask", ["conical flask", "三角瓶", "Erlenmeyer"], "labware",
           ["flask-body", "flask-neck", "flask-liquid", "flask-rim"], {"top": [120, 18], "bottom": [120, 162], "left": [44, 130], "right": [196, 130]},
           ["glass_color", "liquid_color", "liquid_opacity", "uniform_scale"]),
     svg('<ellipse cx="120" cy="164" rx="74" ry="7.5" fill="#9BB3BC" fill-opacity="0.28"/>'
         '<path id="flask-body" d="M98 24 L96 72 L46 144 Q41 154 53 159 Q120 167 187 159 Q199 154 194 144 L144 72 L142 24 Z" fill="#E3F4F8" fill-opacity="0.56" stroke="#3D788C" stroke-width="2.1" stroke-linejoin="round"/>'
         '<path d="M101 28 L99 73 L52 144 Q48 151 58 155 L88 158 L108 73 L108 28 Z" fill="#FFFFFF" fill-opacity="0.44"/>'
         '<path d="M135 28 L135 73 L166 156 L183 155 Q192 152 188 144 L141 73 L139 28 Z" fill="#A6CBD7" fill-opacity="0.34"/>'
         '<path id="flask-liquid" d="M68 114 Q120 123 172 114 L192 145 Q196 153 185 157 Q120 164 55 157 Q44 153 48 145 Z" fill="#46B89A" fill-opacity="0.76" stroke="#2B866E" stroke-width="1.5"/>'
         '<path d="M71 116 L54 145 Q51 151 60 154 L92 158 L101 119 Z" fill="#95E3CC" fill-opacity="0.45"/>'
         '<path d="M148 118 L156 158 L182 155 Q191 152 187 145 L169 116 Z" fill="#237560" fill-opacity="0.35"/>'
         '<ellipse cx="120" cy="114" rx="52" ry="7.5" fill="#89DEC5" fill-opacity="0.82" stroke="#2D8F75" stroke-width="1.4"/>'
         '<ellipse cx="111" cy="113" rx="22" ry="2.5" fill="#DCF8EE" fill-opacity="0.72"/>'
         '<path id="flask-neck" d="M98 24 L96 72 M142 24 L144 72" fill="none" stroke="#3D788C" stroke-width="2.1"/>'
         '<ellipse id="flask-rim" cx="120" cy="24" rx="26" ry="6" fill="#F4FBFD" stroke="#3D788C" stroke-width="2.1"/>'
         '<ellipse cx="120" cy="24" rx="19" ry="3.2" fill="#CBE6EE" stroke="#6B9FB0" stroke-width="1"/>'
         '<path d="M138 92 H152 M144 104 H158 M148 116 H166 M155 128 H174 M160 140 H182" fill="none" stroke="#2B6374" stroke-width="1.3" opacity="0.72"/>'
         '<path id="flask-highlight" d="M62 142 L99 82 L102 34" fill="none" stroke="#FFFFFF" stroke-width="4.2" stroke-linecap="round" opacity="0.78"/>', "flk")),

    (entry("test-tube", "试管", "Test tube", ["test tube", "试管", "culture tube"], "labware",
           ["test-tube-body", "test-tube-liquid", "test-tube-rim"], {"top": [120, 18], "bottom": [120, 166], "left": [88, 92], "right": [152, 92]},
           ["glass_color", "liquid_color", "liquid_opacity", "uniform_scale"]),
     svg('<ellipse cx="120" cy="168" rx="34" ry="5.5" fill="#9BB3BC" fill-opacity="0.28"/>'
         '<path id="test-tube-body" d="M91 26 H149 V132 A29 29 0 0 1 91 132 Z" fill="#E3F4F8" fill-opacity="0.55" stroke="#3D788C" stroke-width="2.1"/>'
         '<path d="M95 30 H108 V152 Q97 146 95 132 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
         '<path d="M135 30 H145 V132 Q144 146 135 153 Z" fill="#A5CBD7" fill-opacity="0.34"/>'
         '<path id="test-tube-liquid" d="M93.5 88 Q120 94 146.5 88 V132 A26.5 26.5 0 0 1 93.5 132 Z" fill="#CE6AA4" fill-opacity="0.78" stroke="#A1447B" stroke-width="1.4"/>'
         '<path d="M96 90 Q104 92 110 92 V153 Q97 146 96 132 Z" fill="#F2AFD5" fill-opacity="0.48"/>'
         '<path d="M133 92 Q140 91 144 90 V132 Q143 145 133 153 Z" fill="#8B3367" fill-opacity="0.35"/>'
         '<ellipse cx="120" cy="88" rx="26.5" ry="5.5" fill="#EEA3CE" fill-opacity="0.86" stroke="#A64880" stroke-width="1.3"/>'
         '<ellipse cx="114" cy="87.2" rx="11" ry="1.9" fill="#FCE2F1" fill-opacity="0.75"/>'
         '<circle cx="112" cy="116" r="2.6" fill="#FCE2F1" fill-opacity="0.65"/>'
         '<circle cx="129" cy="128" r="2.0" fill="#FCE2F1" fill-opacity="0.55"/>'
         '<circle cx="118" cy="139" r="3.1" fill="#FCE2F1" fill-opacity="0.55"/>'
         '<path d="M128 50 H144 M134 62 H144 M128 74 H144 M134 86 H144 M128 98 H144 M134 110 H144" fill="none" stroke="#366C7E" stroke-width="1.3" opacity="0.65"/>'
         '<ellipse id="test-tube-rim" cx="120" cy="26" rx="34" ry="7.2" fill="#F4FBFD" stroke="#3D788C" stroke-width="2.1"/>'
         '<ellipse cx="120" cy="26" rx="26" ry="4" fill="#CBE6EE" stroke="#6B9FB0" stroke-width="1"/>'
         '<path id="test-tube-highlight" d="M100 39 V130" fill="none" stroke="#FFFFFF" stroke-width="4.2" stroke-linecap="round" opacity="0.8"/>'
         '<path d="M107 43 V124" fill="none" stroke="#FFFFFF" stroke-width="1.4" stroke-linecap="round" opacity="0.5"/>', "tt")),

    (entry("conical-tube", "锥形离心管", "Conical centrifuge tube", ["Falcon tube", "centrifuge tube", "离心管"], "labware",
           ["conical-cap", "conical-body", "conical-liquid", "conical-graduations"], {"top": [120, 14], "bottom": [120, 168], "left": [78, 82], "right": [162, 82]},
           ["cap_color", "glass_color", "liquid_color", "uniform_scale"]),
     svg('<ellipse cx="120" cy="170" rx="26" ry="4.5" fill="#9BB3BC" fill-opacity="0.28"/>'
         '<path id="conical-body" d="M86 46 H154 L151 118 L127 162 Q120 170 113 162 L89 118 Z" fill="#E4F4F8" fill-opacity="0.58" stroke="#3D788C" stroke-width="2" stroke-linejoin="round"/>'
         '<path d="M90 48 H104 L106 118 L117 161 L93 118 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
         '<path d="M138 48 H150 L147 118 L124 161 L136 118 Z" fill="#A6CBD7" fill-opacity="0.34"/>'
         '<path id="conical-liquid" d="M90 88 Q120 94 150 88 L148 117 L126 159 Q120 166 114 159 L92 117 Z" fill="#EAA844" fill-opacity="0.82" stroke="#BC7C1E" stroke-width="1.4"/>'
         '<path d="M93 90 L95 117 L116 158 L106 117 L105 91 Z" fill="#FBE0A8" fill-opacity="0.48"/>'
         '<ellipse cx="120" cy="88" rx="30" ry="5.2" fill="#F7CE7E" fill-opacity="0.88" stroke="#C48322" stroke-width="1.3"/>'
         '<rect x="92" y="42" width="56" height="7" rx="2" fill="#C4DFE7" stroke="#4D8596" stroke-width="1.3"/>'
         '<rect id="conical-cap" x="79" y="14" width="82" height="29" rx="5.5" fill="#32839B" stroke="#205C6E" stroke-width="2"/>'
         '<rect x="83" y="16" width="18" height="25" rx="3" fill="#6BB8CE" fill-opacity="0.45"/>'
         '<rect x="142" y="16" width="16" height="25" rx="3" fill="#1C5668" fill-opacity="0.38"/>'
         '<path id="conical-cap-ribs" d="M88 18 V39 M97 18 V39 M106 18 V39 M115 18 V39 M125 18 V39 M134 18 V39 M143 18 V39 M152 18 V39" fill="none" stroke="#B4E4F0" stroke-width="1.6" opacity="0.65"/>'
         '<rect x="94" y="54" width="22" height="36" rx="2" fill="#FFFFFF" fill-opacity="0.65" stroke="#85AEB9" stroke-width="1"/>'
         '<path id="conical-graduations" d="M126 58 H148 M134 70 H148 M126 82 H148 M134 94 H147 M126 106 H146 M132 118 H144" fill="none" stroke="#2D6375" stroke-width="1.4" opacity="0.78"/>'
         '<path d="M97 52 L100 116 L115 154" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" opacity="0.72"/>', "cnt")),

    (entry("petri-dish", "培养皿", "Petri dish", ["Petri", "culture dish", "平皿"], "labware",
           ["petri-lid", "petri-base", "petri-agar", "petri-colonies"], {"top": [120, 44], "bottom": [120, 146], "left": [32, 92], "right": [208, 92]},
           ["glass_color", "agar_color", "colony_color", "uniform_scale"]),
     svg('<ellipse cx="120" cy="144" rx="86" ry="18" fill="#9BB3BC" fill-opacity="0.26"/>'
         '<path id="petri-base" d="M38 86 V118 Q42 142 120 147 Q198 142 202 118 V86 Z" fill="#DDF1F6" fill-opacity="0.62" stroke="#3E7C90" stroke-width="2.1"/>'
         '<ellipse cx="120" cy="116" rx="80" ry="27" fill="#CBE7EE" fill-opacity="0.45"/>'
         '<ellipse id="petri-agar" cx="120" cy="108" rx="76" ry="25.5" fill="#F0C674" fill-opacity="0.82" stroke="#C49235" stroke-width="1.6"/>'
         '<ellipse cx="116" cy="105" rx="64" ry="18" fill="#F9DC9E" fill-opacity="0.52"/>'
         '<g id="petri-colonies">'
         '<ellipse id="petri-colony-1" cx="84" cy="102" rx="9" ry="5.2" fill="#D46577" stroke="#9B3E4E" stroke-width="1.2"/><ellipse cx="82" cy="100.8" rx="3.5" ry="1.6" fill="#F4B2BC" fill-opacity="0.75"/>'
         '<ellipse id="petri-colony-2" cx="126" cy="115" rx="7" ry="4" fill="#D46577" stroke="#9B3E4E" stroke-width="1.1"/><ellipse cx="124.5" cy="114" rx="2.6" ry="1.2" fill="#F4B2BC" fill-opacity="0.75"/>'
         '<ellipse id="petri-colony-3" cx="156" cy="100" rx="10.5" ry="6" fill="#D46577" stroke="#9B3E4E" stroke-width="1.2"/><ellipse cx="153.5" cy="98.6" rx="4" ry="1.8" fill="#F4B2BC" fill-opacity="0.75"/>'
         '<ellipse id="petri-colony-4" cx="112" cy="94" rx="5.5" ry="3.2" fill="#D46577" stroke="#9B3E4E" stroke-width="1.0"/>'
         '<ellipse cx="101" cy="114" rx="4.2" ry="2.5" fill="#E38A98" stroke="#A64C5C" stroke-width="0.9"/>'
         '<ellipse cx="144" cy="112" rx="4.5" ry="2.6" fill="#E38A98" stroke="#A64C5C" stroke-width="0.9"/>'
         '<ellipse cx="68" cy="108" rx="3.8" ry="2.2" fill="#E38A98" stroke="#A64C5C" stroke-width="0.9"/>'
         '</g>'
         '<path id="petri-lid-side" d="M32 74 V92 Q37 118 120 123 Q203 118 208 92 V74" fill="#E7F7FA" fill-opacity="0.34" stroke="#3E7C90" stroke-width="2.1"/>'
         '<ellipse id="petri-lid" cx="120" cy="74" rx="88" ry="30" fill="#EDF9FC" fill-opacity="0.46" stroke="#3E7C90" stroke-width="2.1"/>'
         '<ellipse cx="120" cy="74" rx="82" ry="26" fill="none" stroke="#FFFFFF" stroke-width="1.8" opacity="0.68"/>'
         '<path d="M56 64 Q85 51 124 52" fill="none" stroke="#FFFFFF" stroke-width="4.5" stroke-linecap="round" opacity="0.72"/>'
         '<path d="M46 94 V116" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" opacity="0.65"/>', "ptr")),

    (entry("micropipette", "移液器", "Micropipette", ["pipette", "移液枪", "single channel pipette"], "labware",
           ["pipette-plunger", "pipette-body", "pipette-display", "pipette-shaft", "pipette-tip"], {"top": [120, 6], "bottom": [120, 174], "grip": [120, 68]},
           ["body_color", "accent_color", "tip_color", "uniform_scale", "rotation"], ["front"]),
     svg('<path d="M128 31 C138 31 146 34 150 40 C153 45 151 50 147 49 C144 48 144 43 141 40 C138 37 133 36 128 36 Z" fill="#DCE5EA" stroke="#425965" stroke-width="1.4" stroke-linejoin="round"/>'
         '<path d="M130 33 C138 33 145 36 148 41" fill="none" stroke="#FFFFFF" stroke-width="1.3" stroke-linecap="round" opacity="0.75"/>'
         '<rect id="pipette-ejector" x="97" y="19" width="11" height="12" rx="3" fill="#546F7D" stroke="#2D404A" stroke-width="1.3"/>'
         '<line x1="99" y1="23" x2="106" y2="23" stroke="#263740" stroke-width="0.9"/><line x1="99" y1="26" x2="106" y2="26" stroke="#263740" stroke-width="0.9"/>'
         '<rect x="102" y="30" width="4" height="8" fill="#A9B9C2" stroke="#455B66" stroke-width="1"/>'
         '<rect id="pipette-plunger-stem" x="115.5" y="14" width="9" height="11" rx="1" fill="#B8C7D0" stroke="#425864" stroke-width="1.2"/>'
         '<rect x="113" y="22" width="14" height="4" rx="1.5" fill="#415B69" stroke="#263943" stroke-width="1"/>'
         '<rect x="111" y="13" width="18" height="3.5" rx="1.2" fill="#E3A734" stroke="#966314" stroke-width="1"/>'
         '<path id="pipette-plunger" d="M108 10 C108 6.5 113 5.5 120 5.5 C127 5.5 132 6.5 132 10 L131 13.5 H109 Z" fill="#327F9E" stroke="#1A495C" stroke-width="1.4"/>'
         '<ellipse cx="118" cy="7.5" rx="6.5" ry="1.1" fill="#92D1E8" opacity="0.65"/>'
         '<path d="M109 25 H131 C133 25 134 27 134 29 V33 H106 V29 C106 27 107 25 109 25 Z" fill="#3E5866" stroke="#243742" stroke-width="1.4"/>'
         '<path id="pipette-body" d="M106 33 H134 C135 52 134 74 131 92 L127 101 H113 L109 92 C106 74 105 52 106 33 Z" fill="#EEF4F7" stroke="#435B68" stroke-width="1.5" stroke-linejoin="round"/>'
         '<path d="M108 35 H114 L115 98 L111 92 C108 74 107 52 108 35 Z" fill="#FFFFFF" fill-opacity="0.65"/>'
         '<path d="M126 35 H132 C133 52 132 74 129 92 L125 98 Z" fill="#B7C8D1" fill-opacity="0.45"/>'
         '<path id="pipette-grip" d="M106.5 64 Q120 67.5 133.5 64 L131 90 Q120 93 109 90 Z" fill="#3582A0" stroke="#215569" stroke-width="1.2"/>'
         '<path d="M108 66 L114 67 L115 90 L110 89 Z" fill="#6BB9D4" fill-opacity="0.45"/>'
         '<path d="M111 72 H129 M111.5 77 H128.5 M112 82 H128 M112.5 87 H127.5" fill="none" stroke="#1E4B5E" stroke-width="0.9" opacity="0.35"/>'
         '<path d="M111.5 93.5 Q120 95.5 128.5 93.5 L127.5 97 Q120 99 112.5 97 Z" fill="#E3A734" stroke="#966314" stroke-width="0.9"/>'
         '<rect x="112.5" y="38" width="15" height="23" rx="2.5" fill="#CDD9DF" stroke="#4F6673" stroke-width="1.1"/>'
         '<rect id="pipette-display" x="114.2" y="40" width="11.6" height="19" rx="1.8" fill="#1D2F38" stroke="#121F26" stroke-width="0.9"/>'
         '<line x1="114.8" y1="46.2" x2="125.2" y2="46.2" stroke="#476170" stroke-width="0.7"/>'
         '<line x1="114.8" y1="52.5" x2="125.2" y2="52.5" stroke="#476170" stroke-width="0.7"/>'
         '<rect x="117.5" y="41.8" width="5" height="2.8" rx="0.6" fill="#E9F4F8"/><rect x="117.5" y="48" width="5" height="2.8" rx="0.6" fill="#E9F4F8"/><rect x="117.5" y="54.2" width="5" height="2.8" rx="0.6" fill="#F5C45E"/>'
         '<rect id="pipette-collar" x="111.5" y="101" width="17" height="6.5" rx="2" fill="#A9B9C2" stroke="#415661" stroke-width="1.3"/>'
         '<path id="pipette-shaft" d="M114 107.5 H126 L124.2 138 H115.8 Z" fill="#DCE6EB" stroke="#455D69" stroke-width="1.3"/>'
         '<rect x="115" y="136" width="10" height="3.2" rx="1" fill="#3D5563" stroke="#23343D" stroke-width="0.9"/>'
         '<path d="M116.5 139.2 H123.5 L122.6 150 H117.4 Z" fill="#A8BAC4" stroke="#455C69" stroke-width="1.1"/>'
         '<path d="M117.6 157 Q120 158.6 122.4 157 L120.7 173.5 H119.3 Z" fill="#42B2D4" fill-opacity="0.82"/>'
         '<ellipse cx="120" cy="157" rx="2.4" ry="0.9" fill="#9AE2F5" stroke="#25809E" stroke-width="0.6"/>'
         '<path id="pipette-tip" d="M115.6 146 H124.4 L123.6 153 L120.8 174 H119.2 L116.4 153 Z" fill="#DEF2F8" fill-opacity="0.56" stroke="#538596" stroke-width="1.2" stroke-linejoin="round"/>'
         '<rect x="115" y="145" width="10" height="2" rx="0.7" fill="#D5EDF5" stroke="#538596" stroke-width="0.9"/>'
         '<path id="pipette-highlight" d="M110 38 V61" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" opacity="0.8"/>', "pip")),

    # --- Core Instruments (3, high-detail layered 3D benchtop equipment) ---
    (entry("compound-microscope", "复式显微镜", "Compound microscope", ["microscope", "显微镜", "light microscope"], "instruments",
           ["microscope-base", "microscope-arm", "microscope-stage", "microscope-eyepiece", "microscope-objectives", "microscope-focus"], {"top": [82, 16], "bottom": [120, 166], "sample": [112, 108]},
           ["body_color", "accent_color", "uniform_scale"], ["side"]),
     svg('<ellipse cx="118" cy="166" rx="78" ry="6.5" fill="#8EA6B0" fill-opacity="0.28"/>'
         '<path id="microscope-arm" d="M140 44 C178 52 192 84 188 114 C185 135 170 148 152 152 L138 134 C154 128 164 114 164 96 C164 76 150 64 130 62 Z" fill="#E3ECEF" stroke="#36505C" stroke-width="2" stroke-linejoin="round"/>'
         '<path d="M143 49 C174 58 184 85 182 111 C179 128 168 140 155 144 L148 135 C160 129 170 115 170 96 C170 76 158 61 138 56 Z" fill="#B6CAD2" fill-opacity="0.55"/>'
         '<path d="M146 53 C172 62 179 84 178 106" fill="none" stroke="#FFFFFF" stroke-width="2.6" stroke-linecap="round" opacity="0.72"/>'
         '<path d="M142 56 L158 64 C164 72 167 84 166 96 L154 96 C155 84 150 72 138 66 Z" fill="#3A869B" fill-opacity="0.88" stroke="#245D6E" stroke-width="1.3"/>'
         '<path id="microscope-base" d="M40 150 Q42 136 62 133 H156 Q178 136 196 152 L192 163 Q190 166 184 166 H50 Q41 166 40 157 Z" fill="#E5EEF1" stroke="#36505C" stroke-width="2" stroke-linejoin="round"/>'
         '<path d="M44 154 H192 L190 163 Q188 165 182 165 H51 Q44 165 44 159 Z" fill="#C4D4DA"/>'
         '<path d="M52 137 H154" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" opacity="0.78"/>'
         '<rect x="52" y="156" width="12" height="5" rx="2" fill="#324B56"/><rect x="168" y="156" width="12" height="5" rx="2" fill="#324B56"/>'
         '<ellipse id="microscope-light" cx="114" cy="138" rx="17" ry="6" fill="#F8DE8C" stroke="#B08A28" stroke-width="1.6"/>'
         '<ellipse cx="114" cy="137" rx="11" ry="3.4" fill="#FFF7D6"/>'
         '<path id="microscope-condenser" d="M98 117 H130 L125 130 H103 Z" fill="#92AAB3" stroke="#3B5561" stroke-width="1.6"/>'
         '<rect x="104" y="122" width="20" height="3.5" rx="1" fill="#38515C"/>'
         '<path id="microscope-stage" d="M62 108 H158 L165 117 H58 Z" fill="#2F4651" stroke="#1C2E36" stroke-width="1.8" stroke-linejoin="round"/>'
         '<line x1="65" y1="110.5" x2="155" y2="110.5" stroke="#62808E" stroke-width="1.3" opacity="0.7"/>'
         '<rect x="92" y="104" width="44" height="3.5" rx="1" fill="#E4F5F8" stroke="#5A8B99" stroke-width="1"/>'
         '<line id="microscope-stage-clip" x1="88" y1="103" x2="108" y2="103" stroke="#D9A73E" stroke-width="2.6" stroke-linecap="round"/>'
         '<line x1="121" y1="103" x2="139" y2="103" stroke="#D9A73E" stroke-width="2.6" stroke-linecap="round"/>'
         '<path id="microscope-eyepiece" d="M52 24 L86 14 L94 27 L60 39 Z" fill="#2B434E" stroke="#1A2C34" stroke-width="1.7" stroke-linejoin="round"/>'
         '<path d="M55 25 L84 17" fill="none" stroke="#6E8E9C" stroke-width="2" stroke-linecap="round" opacity="0.65"/>'
         '<path id="microscope-eyepiece-tube" d="M68 35 L92 27 L102 41 L80 49 Z" fill="#B5C7CE" stroke="#3B5662" stroke-width="1.6"/>'
         '<path id="microscope-head" d="M77 38 L124 44 L138 64 L118 78 L75 56 Z" fill="#ECF3F5" stroke="#36505C" stroke-width="2" stroke-linejoin="round"/>'
         '<path d="M82 42 L121 47 L129 61 L114 71 L80 54 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
         '<ellipse id="microscope-nosepiece" cx="115" cy="77" rx="26" ry="8.5" fill="#36515D" stroke="#20353F" stroke-width="1.8"/>'
         '<ellipse cx="115" cy="75.5" rx="20" ry="4.5" fill="#5D7D8C" fill-opacity="0.5"/>'
         '<g id="microscope-objectives">'
         '<path id="microscope-objective-1" d="M93 80 L103 83 L98 101 L88 98 Z" fill="#DCE6EA" stroke="#39525E" stroke-width="1.4"/><line x1="91" y1="92" x2="100" y2="95" stroke="#D95D52" stroke-width="2.2"/>'
         '<path id="microscope-objective-2" d="M110 84 H122 L121 103 H111 Z" fill="#DCE6EA" stroke="#39525E" stroke-width="1.4"/><line x1="111" y1="96" x2="121" y2="96" stroke="#3B9E7E" stroke-width="2.4"/>'
         '<path id="microscope-objective-3" d="M130 82 L140 79 L146 97 L136 100 Z" fill="#DCE6EA" stroke="#39525E" stroke-width="1.4"/><line x1="133" y1="92" x2="143" y2="89" stroke="#3B89B8" stroke-width="2.2"/>'
         '</g>'
         '<g id="microscope-focus">'
         '<circle id="microscope-focus-large" cx="164" cy="116" r="14.5" fill="#3C879C" stroke="#245B6B" stroke-width="1.8"/>'
         '<circle cx="164" cy="116" r="11" fill="#57A4BA" stroke="#2B6B7D" stroke-width="1"/>'
         '<circle id="microscope-focus-small" cx="164" cy="116" r="6.5" fill="#DCE8EC" stroke="#395561" stroke-width="1.4"/>'
         '<circle cx="162" cy="114" r="2.2" fill="#FFFFFF" opacity="0.75"/>'
         '</g>'
         '<circle cx="152" cy="147" r="4.5" fill="#46AD8F" stroke="#256E59" stroke-width="1.2"/>', "mic")),

    (entry("benchtop-centrifuge", "台式离心机", "Benchtop centrifuge", ["centrifuge", "microcentrifuge", "离心机"], "instruments",
           ["centrifuge-body", "centrifuge-lid", "centrifuge-rotor", "centrifuge-display", "centrifuge-controls"], {"top": [120, 10], "bottom": [120, 165], "front": [120, 145]},
           ["body_color", "accent_color", "display_color", "uniform_scale"]),
     svg('<ellipse cx="120" cy="166" rx="82" ry="6.5" fill="#8EA6B0" fill-opacity="0.28"/>'
         '<path id="centrifuge-lid" d="M56 62 Q58 20 92 10 H148 Q182 20 184 62 L170 68 Q120 46 70 68 Z" fill="#DCE7EB" stroke="#38535E" stroke-width="2" stroke-linejoin="round"/>'
         '<path d="M64 58 Q66 25 94 15 H146 Q174 25 176 58 L166 63 Q120 44 74 63 Z" fill="#BBD3DB" fill-opacity="0.55"/>'
         '<ellipse id="centrifuge-lid-window" cx="120" cy="39" rx="39" ry="18" fill="#E6F4F7" stroke="#5E8E9B" stroke-width="1.6"/>'
         '<path d="M90 34 Q108 24 134 26" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" opacity="0.78"/>'
         '<rect id="centrifuge-hinge" x="96" y="57" width="48" height="11" rx="4" fill="#496470" stroke="#2A3E47" stroke-width="1.5"/>'
         '<path id="centrifuge-body" d="M36 78 Q38 64 55 61 H185 Q202 64 204 78 L196 151 Q195 162 182 163 H58 Q45 162 44 151 Z" fill="#E9F0F3" stroke="#38535E" stroke-width="2" stroke-linejoin="round"/>'
         '<path d="M40 80 L48 150 Q49 158 59 159 H78 L72 65 H56 Q42 68 40 80 Z" fill="#FFFFFF" fill-opacity="0.52"/>'
         '<path d="M168 65 H184 Q198 68 200 80 L192 150 Q191 158 181 159 H162 Z" fill="#C4D4DA" fill-opacity="0.45"/>'
         '<rect x="52" y="160" width="16" height="5" rx="2" fill="#324B56"/><rect x="172" y="160" width="16" height="5" rx="2" fill="#324B56"/>'
         '<ellipse id="centrifuge-chamber" cx="120" cy="79" rx="64" ry="27" fill="#6D8994" stroke="#36515C" stroke-width="2"/>'
         '<ellipse cx="120" cy="80" rx="57" ry="23" fill="#48636E"/>'
         '<ellipse id="centrifuge-rotor" cx="120" cy="79" rx="46" ry="20" fill="#2A444F" stroke="#1A2E36" stroke-width="1.8"/>'
         '<ellipse cx="120" cy="78" rx="42" ry="17" fill="#395966"/>'
         '<circle id="centrifuge-hub" cx="120" cy="78" r="9.5" fill="#B5CDD4" stroke="#3E5C68" stroke-width="1.6"/>'
         '<circle cx="118" cy="76" r="3.2" fill="#FFFFFF" opacity="0.72"/>'
         '<g id="centrifuge-wells">'
         '<ellipse id="centrifuge-well-1" cx="92" cy="72" rx="6.5" ry="4.5" fill="#C8EBF2" stroke="#223A44" stroke-width="1.2"/>'
         '<ellipse id="centrifuge-well-2" cx="109" cy="65" rx="6.5" ry="4.5" fill="#C8EBF2" stroke="#223A44" stroke-width="1.2"/>'
         '<ellipse id="centrifuge-well-3" cx="133" cy="66" rx="6.5" ry="4.5" fill="#C8EBF2" stroke="#223A44" stroke-width="1.2"/>'
         '<ellipse id="centrifuge-well-4" cx="148" cy="78" rx="6.5" ry="4.5" fill="#C8EBF2" stroke="#223A44" stroke-width="1.2"/>'
         '<ellipse id="centrifuge-well-5" cx="135" cy="90" rx="6.5" ry="4.5" fill="#C8EBF2" stroke="#223A44" stroke-width="1.2"/>'
         '<ellipse id="centrifuge-well-6" cx="108" cy="90" rx="6.5" ry="4.5" fill="#C8EBF2" stroke="#223A44" stroke-width="1.2"/>'
         '<ellipse id="centrifuge-well-7" cx="90" cy="83" rx="6.5" ry="4.5" fill="#C8EBF2" stroke="#223A44" stroke-width="1.2"/>'
         '</g>'
         '<rect id="centrifuge-panel" x="56" y="113" width="128" height="38" rx="7" fill="#3B8499" stroke="#265A69" stroke-width="1.6"/>'
         '<rect x="61" y="117" width="118" height="30" rx="5" fill="#D4E2E6" stroke="#5A7680" stroke-width="1.2"/>'
         '<rect id="centrifuge-display" x="69" y="122" width="58" height="20" rx="3" fill="#1A323B" stroke="#102128" stroke-width="1.4"/>'
         '<path d="M75 135 H96 M75 128 H88 M104 128 H120 M104 135 H116" fill="none" stroke="#64DFC4" stroke-width="1.8" stroke-linecap="round"/>'
         '<g id="centrifuge-controls">'
         '<circle id="centrifuge-start" cx="145" cy="132" r="7.5" fill="#3EAC8B" stroke="#226E58" stroke-width="1.5"/>'
         '<polygon points="143,128.5 149,132 143,135.5" fill="#E8FAF4"/>'
         '<circle id="centrifuge-stop" cx="166" cy="132" r="7.5" fill="#DF6E62" stroke="#9B3E35" stroke-width="1.5"/>'
         '<rect x="163" y="129" width="6" height="6" rx="1" fill="#FDECEB"/>'
         '</g>', "cen")),

    (entry("pcr-thermocycler", "PCR扩增仪", "PCR thermocycler", ["PCR machine", "thermal cycler", "PCR仪"], "instruments",
           ["pcr-body", "pcr-lid", "pcr-hinge", "pcr-block", "pcr-display", "pcr-controls"], {"top": [120, 10], "bottom": [120, 165], "sample": [120, 88]},
           ["body_color", "lid_color", "accent_color", "display_color", "uniform_scale"]),
     svg('<ellipse cx="120" cy="166" rx="78" ry="6" fill="#8EA6B0" fill-opacity="0.28"/>'
         '<path id="pcr-lid" d="M68 61 L75 18 Q77 10 87 10 H163 Q173 10 175 18 L182 61 Z" fill="#4E8D9E" stroke="#2D5866" stroke-width="2" stroke-linejoin="round"/>'
         '<path d="M78 20 Q80 14 88 14 H162 Q170 14 172 20 L177 56 H73 Z" fill="#6CA7B8" fill-opacity="0.45"/>'
         '<path id="pcr-heated-plate" d="M88 50 L93 24 H157 L162 50 Z" fill="#D5E1E5" stroke="#4D6973" stroke-width="1.6"/>'
         '<path d="M98 31 H152 M96 38 H154 M94 45 H156" fill="none" stroke="#89A2AB" stroke-width="1.4" opacity="0.7"/>'
         '<path id="pcr-lid-handle" d="M101 17 Q125 9 149 17" fill="none" stroke="#29434D" stroke-width="4" stroke-linecap="round"/>'
         '<rect id="pcr-hinge" x="93" y="55" width="54" height="12" rx="3.5" fill="#46606B" stroke="#283C45" stroke-width="1.5"/>'
         '<path id="pcr-body" d="M38 87 L58 62 H182 L202 87 L191 158 Q190 163 183 163 H57 Q50 163 49 158 Z" fill="#E9F0F3" stroke="#36515C" stroke-width="2" stroke-linejoin="round"/>'
         '<path d="M43 88 L52 157 Q53 160 58 160 H74 L68 66 H60 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
         '<path d="M170 66 H180 L197 88 L188 157 Q187 160 182 160 H166 Z" fill="#C4D4DA" fill-opacity="0.42"/>'
         '<path id="pcr-block" d="M58 84 L74 67 H166 L182 84 L169 109 H71 Z" fill="#9BB3BC" stroke="#4B6670" stroke-width="1.7" stroke-linejoin="round"/>'
         '<path d="M66 84 L79 71 H161 L174 84 L163 104 H77 Z" fill="#C8D9DF"/>'
         '<g id="pcr-wells">' + ''.join(
             f'<circle id="pcr-well-{r*6+c+1}" cx="{82+c*15.2:.1f}" cy="{78+r*10.5:.1f}" r="3.3" fill="#355B68" stroke="#1E3942" stroke-width="0.9"/>'
             for r in range(3) for c in range(6)
         ) + '</g>'
         '<path id="pcr-front-panel" d="M56 116 H184 L179 152 H61 Z" fill="#CEDCE0" stroke="#54707A" stroke-width="1.6" stroke-linejoin="round"/>'
         '<rect id="pcr-display" x="68" y="123" width="66" height="22" rx="3" fill="#1A323B" stroke="#102128" stroke-width="1.5"/>'
         '<polyline points="73,140 82,140 86,128 96,128 101,137 112,137 117,130 128,130" fill="none" stroke="#64DFC4" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
         '<g id="pcr-controls">'
         '<circle id="pcr-control-1" cx="150" cy="128" r="4.5" fill="#E8F1F4" stroke="#536E78" stroke-width="1.3"/>'
         '<circle id="pcr-control-2" cx="166" cy="128" r="4.5" fill="#E8F1F4" stroke="#536E78" stroke-width="1.3"/>'
         '<circle id="pcr-control-3" cx="150" cy="141" r="4.8" fill="#3EAC8B" stroke="#226E58" stroke-width="1.3"/>'
         '<circle id="pcr-control-4" cx="166" cy="141" r="4.8" fill="#DF6E62" stroke="#9B3E35" stroke-width="1.3"/>'
         '</g>', "pcr")),
]

ASSETS.extend(extended_assets(entry, svg))


def main():
    for item, content in ASSETS:
        destination = ROOT / item["file"]
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8")
    manifest = {
        "schema_version": "1.0", "library_name": "SVS Scientific Core Library",
        "provenance": "Independently authored generic scientific vectors; no vendor or third-party artwork.",
        "base_view_box": [0, 0, 240, 180], "asset_count": len(ASSETS),
        "assets": [item for item, _ in ASSETS],
    }
    (ROOT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "BUILT", "asset_count": len(ASSETS), "manifest": str(ROOT / "manifest.json")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
