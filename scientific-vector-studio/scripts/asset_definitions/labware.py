"""High-detail generic labware vectors authored for SVS."""


def assets(entry, svg):
    common = ["fill_colors", "stroke_color", "uniform_scale"]
    liquid = ["glass_color", "liquid_color", "liquid_opacity", "uniform_scale"]
    return [
        (entry("volumetric-flask", "容量瓶", "Volumetric flask", ["volumetric flask", "measuring flask", "容量瓶"], "labware",
               ["volumetric-body", "volumetric-neck", "volumetric-mark", "volumetric-liquid"], {"top": [120, 14], "bottom": [120, 166]}, liquid),
         svg('<ellipse cx="120" cy="166" rx="58" ry="6.5" fill="#9BB3BC" fill-opacity="0.28"/>'
             '<path id="volumetric-body" d="M106 72 C66 86 58 118 62 146 C64 159 88 164 120 164 C152 164 176 159 178 146 C182 118 174 86 134 72 Z" fill="#E3F4F8" fill-opacity="0.56" stroke="#3D788C" stroke-width="2.1"/>'
             '<path d="M108 75 C75 88 67 116 70 144 C72 153 84 158 98 160 L108 75 Z" fill="#FFFFFF" fill-opacity="0.44"/>'
             '<path d="M132 75 L144 160 C158 158 168 153 170 144 C173 116 165 88 132 75 Z" fill="#A5CBD7" fill-opacity="0.34"/>'
             '<path id="volumetric-liquid" d="M65 124 Q120 132 175 124 C178 138 176 149 172 153 C158 161 82 161 68 153 C64 149 62 138 65 124 Z" fill="#46B89A" fill-opacity="0.78" stroke="#29846C" stroke-width="1.4"/>'
             '<ellipse cx="120" cy="124" rx="55" ry="7" fill="#8CDFC8" fill-opacity="0.82" stroke="#2C8F74" stroke-width="1.3"/>'
             '<path id="volumetric-neck" d="M107 20 H133 L135 76 H105 Z" fill="#E9F7FA" fill-opacity="0.62" stroke="#3D788C" stroke-width="2.1"/>'
             '<rect x="110" y="23" width="6" height="50" fill="#FFFFFF" fill-opacity="0.55"/>'
             '<ellipse id="volumetric-rim" cx="120" cy="20" rx="17" ry="5" fill="#F5FCFD" stroke="#3D788C" stroke-width="2"/>'
             '<ellipse cx="120" cy="20" rx="11.5" ry="2.6" fill="#CBE6EE" stroke="#6B9FB0" stroke-width="0.9"/>'
             '<line id="volumetric-mark" x1="101" y1="54" x2="139" y2="54" stroke="#C24250" stroke-width="2.4" stroke-linecap="round"/>'
             '<path d="M76 138 C76 112 88 92 106 82" fill="none" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round" opacity="0.76"/>', "vol")),

        (entry("round-bottom-flask", "圆底烧瓶", "Round-bottom flask", ["boiling flask", "round flask", "圆底瓶"], "labware",
               ["round-flask-body", "round-flask-neck", "round-flask-liquid"], {"top": [120, 16], "bottom": [120, 166]}, liquid),
         svg('<ellipse cx="120" cy="168" rx="46" ry="5.5" fill="#9BB3BC" fill-opacity="0.26"/>'
             '<path id="round-flask-body" d="M104 64 C68 72 56 98 58 122 C60 150 86 166 120 166 C154 166 180 150 182 122 C184 98 172 72 136 64 Z" fill="#E3F4F8" fill-opacity="0.56" stroke="#3D788C" stroke-width="2.1"/>'
             '<path d="M105 68 C74 76 64 98 66 122 C68 140 80 154 96 160 C84 146 78 128 82 104 C86 86 96 74 105 68 Z" fill="#FFFFFF" fill-opacity="0.46"/>'
             '<path id="round-flask-liquid" d="M62 122 Q120 132 178 122 C176 148 152 163 120 163 C88 163 64 148 62 122 Z" fill="#CC71A4" fill-opacity="0.78" stroke="#9B4677" stroke-width="1.4"/>'
             '<ellipse cx="120" cy="122" rx="58" ry="8" fill="#EAA5CB" fill-opacity="0.84" stroke="#A34D7E" stroke-width="1.3"/>'
             '<ellipse cx="110" cy="121" rx="22" ry="2.6" fill="#FCE2F0" fill-opacity="0.74"/>'
             '<path id="round-flask-neck" d="M105 20 H135 L137 68 H103 Z" fill="#E9F7FA" fill-opacity="0.62" stroke="#3D788C" stroke-width="2.1"/>'
             '<rect x="108" y="23" width="6.5" height="42" fill="#FFFFFF" fill-opacity="0.55"/>'
             '<ellipse id="round-flask-rim" cx="120" cy="20" rx="19" ry="5.2" fill="#F5FCFD" stroke="#3D788C" stroke-width="2"/>'
             '<path d="M74 114 C75 94 86 80 100 74" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity="0.76"/>', "rbf")),

        (entry("graduated-cylinder", "量筒", "Graduated cylinder", ["measuring cylinder", "graduated cylinder", "量筒"], "labware",
               ["cylinder-body", "cylinder-base", "cylinder-liquid", "cylinder-graduations"], {"top": [120, 14], "bottom": [120, 166]}, liquid),
         svg('<ellipse cx="120" cy="167" rx="58" ry="6" fill="#9BB3BC" fill-opacity="0.28"/>'
             '<path id="cylinder-base" d="M74 149 H166 L177 161 Q178 165 172 165 H68 Q62 165 63 161 Z" fill="#BBD9E2" stroke="#3D788C" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M76 151 H164 L169 156 H71 Z" fill="#E4F4F8" fill-opacity="0.75"/>'
             '<path id="cylinder-body" d="M93 20 L98 150 H142 L147 20 Z" fill="#E4F5F8" fill-opacity="0.56" stroke="#3D788C" stroke-width="2.1" stroke-linejoin="round"/>'
             '<path d="M96 24 H108 L110 148 H100 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<path d="M133 24 H144 L140 148 H131 Z" fill="#A5CBD7" fill-opacity="0.34"/>'
             '<path id="cylinder-liquid" d="M97 86 Q120 91 143 86 L141 148 H99 Z" fill="#3FAFD4" fill-opacity="0.78" stroke="#2482A1" stroke-width="1.4"/>'
             '<path d="M99 88 L108 89 L109 147 H100 Z" fill="#8FE1F7" fill-opacity="0.48"/>'
             '<path d="M132 89 L141 88 L140 147 H131 Z" fill="#1F7A99" fill-opacity="0.34"/>'
             '<ellipse cx="120" cy="86" rx="23" ry="4.5" fill="#8CDDF4" fill-opacity="0.86" stroke="#288DAD" stroke-width="1.3"/>'
             '<ellipse cx="115" cy="85.4" rx="10" ry="1.6" fill="#E2F8FE" fill-opacity="0.78"/>'
             '<path id="cylinder-graduations" d="M114 34 H143 M125 43 H143 M114 52 H143 M125 61 H143 M114 70 H143 M125 79 H142 M114 88 H142 M125 97 H142 M114 106 H142 M125 115 H141 M114 124 H141 M125 133 H141" fill="none" stroke="#2C6273" stroke-width="1.4" stroke-linecap="round" opacity="0.8"/>'
             '<path id="cylinder-rim" d="M86 19 Q115 13 142 17 Q152 18 158 14 Q155 24 144 25 H96 Q88 25 86 19 Z" fill="#F5FCFD" stroke="#3D788C" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M101 30 L104 142" fill="none" stroke="#FFFFFF" stroke-width="3.4" stroke-linecap="round" opacity="0.78"/>', "cyl")),

        (entry("reagent-bottle", "试剂瓶", "Reagent bottle", ["media bottle", "laboratory bottle", "试剂瓶"], "labware",
               ["reagent-cap", "reagent-body", "reagent-label", "reagent-liquid"], {"top": [120, 14], "bottom": [120, 166]}, liquid),
         svg('<ellipse cx="120" cy="167" rx="58" ry="6" fill="#9BB3BC" fill-opacity="0.28"/>'
             '<path id="reagent-body" d="M88 45 H152 C168 49 172 64 174 82 L175 148 C175 160 166 165 152 165 H88 C74 165 65 160 65 148 L66 82 C68 64 72 49 88 45 Z" fill="#E4F4F8" fill-opacity="0.58" stroke="#3D788C" stroke-width="2.1"/>'
             '<path d="M88 48 H100 L96 162 H86 C75 162 69 158 69 148 L70 82 C72 66 76 52 88 48 Z" fill="#FFFFFF" fill-opacity="0.46"/>'
             '<path d="M144 48 H152 C164 52 168 66 170 82 L171 148 C171 158 165 162 154 162 H144 Z" fill="#A5CBD7" fill-opacity="0.34"/>'
             '<path id="reagent-liquid" d="M68 106 Q120 113 172 106 L173 148 C173 158 165 162 152 162 H88 C75 162 67 158 67 148 Z" fill="#E8AE4E" fill-opacity="0.82" stroke="#BC7F20" stroke-width="1.4"/>'
             '<ellipse cx="120" cy="106" rx="52" ry="6.5" fill="#F8D286" fill-opacity="0.86" stroke="#C28524" stroke-width="1.3"/>'
             '<rect id="reagent-label" x="78" y="68" width="84" height="48" rx="4" fill="#FFFFFF" fill-opacity="0.94" stroke="#7A9CA8" stroke-width="1.5"/>'
             '<rect x="78" y="68" width="84" height="10" rx="2" fill="#3B879E"/>'
             '<path d="M88 89 H148 M88 98 H136 M88 106 H124" fill="none" stroke="#9AB2BC" stroke-width="2.2" stroke-linecap="round"/>'
             '<rect x="90" y="40" width="60" height="7" rx="2" fill="#C4DFE7" stroke="#4D8596" stroke-width="1.3"/>'
             '<rect id="reagent-cap" x="83" y="14" width="74" height="27" rx="5.5" fill="#32839B" stroke="#1E5B6E" stroke-width="2"/>'
             '<rect x="87" y="16" width="16" height="23" rx="3" fill="#6EBAD0" fill-opacity="0.45"/>'
             '<path id="reagent-cap-ribs" d="M93 18 V37 M104 18 V37 M115 18 V37 M126 18 V37 M137 18 V37 M148 18 V37" fill="none" stroke="#B6E4F0" stroke-width="1.6" opacity="0.65"/>'
             '<path d="M75 74 V146" fill="none" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round" opacity="0.72"/>', "rgt")),

        (entry("microcentrifuge-tube", "微量离心管", "Microcentrifuge tube", ["Eppendorf tube", "microtube", "EP管"], "labware",
               ["microtube-body", "microtube-cap", "microtube-liquid"], {"top": [116, 18], "bottom": [120, 168]}, liquid),
         svg('<ellipse cx="120" cy="170" rx="22" ry="4" fill="#9BB3BC" fill-opacity="0.28"/>'
             '<path id="microtube-hinge" d="M156 27 C178 24 190 32 192 48" fill="none" stroke="#3B7B8E" stroke-width="3.8" stroke-linecap="round"/>'
             '<ellipse id="microtube-open-cap" cx="194" cy="54" rx="22" ry="9" fill="#B5E0EB" stroke="#3B7B8E" stroke-width="1.9" transform="rotate(18 194 54)"/>'
             '<ellipse cx="192" cy="53" rx="13" ry="4.5" fill="#DFF5FA" stroke="#6FA6B5" stroke-width="1" transform="rotate(18 192 53)"/>'
             '<path id="microtube-body" d="M88 40 H152 L147 116 L126 162 Q120 170 114 162 L93 116 Z" fill="#E5F4F8" fill-opacity="0.6" stroke="#3D788C" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M92 43 H104 L106 116 L117 160 L96 116 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<path id="microtube-liquid" d="M93 90 Q120 96 147 90 L145 115 L125 159 Q120 166 115 159 L95 115 Z" fill="#D16FA1" fill-opacity="0.8" stroke="#A14477" stroke-width="1.4"/>'
             '<ellipse cx="120" cy="90" rx="27" ry="4.8" fill="#F0A5CC" fill-opacity="0.86" stroke="#A64A7C" stroke-width="1.2"/>'
             '<path id="microtube-cap" d="M82 28 Q82 18 93 18 H147 Q158 18 158 28 V40 H82 Z" fill="#6DB6C9" stroke="#347284" stroke-width="2" stroke-linejoin="round"/>'
             '<rect x="86" y="21" width="16" height="16" rx="2.5" fill="#A9DFED" fill-opacity="0.5"/>'
             '<line x1="82" y1="35" x2="158" y2="35" stroke="#347284" stroke-width="1.4"/>'
             '<path d="M126 56 H144 M133 68 H144 M126 80 H144 M133 92 H143 M126 104 H142" fill="none" stroke="#346B7D" stroke-width="1.3" opacity="0.72"/>'
             '<path d="M98 48 L101 114 L115 152" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity="0.74"/>', "ep")),

        (entry("cryovial", "冻存管", "Cryovial", ["cryogenic vial", "freezing tube", "冻存管"], "labware",
               ["cryovial-cap", "cryovial-body", "cryovial-label", "cryovial-liquid"], {"top": [120, 12], "bottom": [120, 166]}, liquid),
         svg('<ellipse cx="120" cy="168" rx="34" ry="5" fill="#9BB3BC" fill-opacity="0.28"/>'
             '<path id="cryovial-body" d="M87 50 H153 L151 146 Q149 164 120 166 Q91 164 89 146 Z" fill="#E5F4F8" fill-opacity="0.6" stroke="#3D788C" stroke-width="2"/>'
             '<path d="M91 53 H104 V156 Q93 152 91 145 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<path id="cryovial-liquid" d="M90 112 Q120 118 150 112 L149 146 Q147 161 120 163 Q93 161 91 146 Z" fill="#52BA9A" fill-opacity="0.8" stroke="#2D8A6E" stroke-width="1.4"/>'
             '<ellipse cx="120" cy="112" rx="30" ry="5" fill="#95E3CB" fill-opacity="0.86" stroke="#349477" stroke-width="1.2"/>'
             '<rect id="cryovial-label" x="96" y="64" width="48" height="38" rx="3" fill="#FFFFFF" fill-opacity="0.92" stroke="#85A4AE" stroke-width="1.3"/>'
             '<path d="M102 74 H138 M102 83 H132 M102 92 H126" fill="none" stroke="#9EB5BE" stroke-width="2" stroke-linecap="round"/>'
             '<rect x="86" y="47" width="68" height="5" rx="2" fill="#E0A53C" stroke="#9B6D1A" stroke-width="1.1"/>'
             '<rect id="cryovial-cap" x="81" y="12" width="78" height="36" rx="7" fill="#3D91A8" stroke="#246375" stroke-width="2"/>'
             '<rect x="85" y="15" width="16" height="30" rx="3" fill="#7CC8DC" fill-opacity="0.45"/>'
             '<path id="cryovial-cap-ribs" d="M92 16 V44 M103 16 V44 M114 16 V44 M126 16 V44 M137 16 V44 M148 16 V44" fill="none" stroke="#BDE8F2" stroke-width="1.6" opacity="0.65"/>', "cry")),

        (entry("sample-vial", "样品瓶", "Sample vial", ["HPLC vial", "autosampler vial", "进样瓶"], "labware",
               ["vial-cap", "vial-body", "vial-liquid"], {"top": [120, 20], "bottom": [120, 162]}, liquid),
         svg('<ellipse cx="120" cy="164" rx="38" ry="5.5" fill="#9BB3BC" fill-opacity="0.28"/>'
             '<path id="vial-body" d="M96 48 H144 L154 66 V146 Q154 161 138 161 H102 Q86 161 86 146 V66 Z" fill="#E5F4F8" fill-opacity="0.58" stroke="#3D788C" stroke-width="2.1" stroke-linejoin="round"/>'
             '<path d="M98 51 H108 L104 158 H100 Q90 158 90 146 V66 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<path id="vial-liquid" d="M88 104 Q120 110 152 104 V146 Q152 158 138 158 H102 Q88 158 88 146 Z" fill="#63A5D8" fill-opacity="0.8" stroke="#3877A8" stroke-width="1.4"/>'
             '<ellipse cx="120" cy="104" rx="32" ry="5" fill="#A5D4F5" fill-opacity="0.86" stroke="#4282B3" stroke-width="1.2"/>'
             '<path d="M132 76 H148 M137 88 H148 M132 100 H148 M137 112 H148 M132 124 H148" fill="none" stroke="#346B7D" stroke-width="1.3" opacity="0.72"/>'
             '<rect id="vial-cap" x="88" y="21" width="64" height="27" rx="5" fill="#32535E" stroke="#1D363F" stroke-width="2"/>'
             '<rect x="92" y="23" width="14" height="23" rx="2.5" fill="#618694" fill-opacity="0.45"/>'
             '<ellipse id="vial-septum" cx="120" cy="25" rx="20" ry="4" fill="#E3EDF0" stroke="#6E8994" stroke-width="1.4"/>'
             '<ellipse cx="120" cy="25" rx="10" ry="2" fill="#D45B65" fill-opacity="0.75"/>'
             '<path d="M95 72 V146" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" opacity="0.76"/>', "vil")),

        (entry("cuvette", "比色皿", "Cuvette", ["spectrophotometer cuvette", "cuvette", "比色皿"], "labware",
               ["cuvette-body", "cuvette-window", "cuvette-liquid"], {"top": [120, 18], "bottom": [120, 162]}, liquid),
         svg('<ellipse cx="120" cy="164" rx="54" ry="5.5" fill="#9BB3BC" fill-opacity="0.26"/>'
             '<rect id="cuvette-body" x="70" y="22" width="100" height="139" rx="4" fill="#E3F4F8" fill-opacity="0.54" stroke="#3D788C" stroke-width="2.1"/>'
             '<rect x="73" y="26" width="14" height="131" fill="#C4E2EB" fill-opacity="0.55"/>'
             '<rect x="153" y="26" width="14" height="131" fill="#A6CBD7" fill-opacity="0.48"/>'
             '<path id="cuvette-liquid" d="M80 86 Q120 91 160 86 V154 H80 Z" fill="#4FAED9" fill-opacity="0.78" stroke="#2A80A8" stroke-width="1.4"/>'
             '<ellipse cx="120" cy="86" rx="40" ry="4.5" fill="#9CE0FA" fill-opacity="0.86" stroke="#328BB5" stroke-width="1.2"/>'
             '<rect id="cuvette-window" x="85" y="40" width="70" height="108" rx="2.5" fill="#FFFFFF" fill-opacity="0.18" stroke="#6E9FAD" stroke-width="1.4"/>'
             '<path d="M92 48 L114 48 L92 80 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<path id="cuvette-rim" d="M68 20 H172 L164 30 H76 Z" fill="#F5FCFD" stroke="#3D788C" stroke-width="2" stroke-linejoin="round"/>'
             '<polygon points="120,46 125,53 115,53" fill="#3D788C" opacity="0.65"/>', "cuv")),

        (entry("well-plate-96", "96孔板", "96-well plate", ["microplate", "96 well plate", "酶标板"], "labware",
               ["well-plate-body", "well-plate-wells"], {"top": [120, 34], "bottom": [120, 148]}, common, ["perspective"]),
         svg('<path d="M24 134 L46 150 H190 L218 68 L212 58 L184 142 H44 Z" fill="#9BB3BC" fill-opacity="0.32"/>'
             '<path d="M28 66 L44 144 H185 L214 62 V74 L185 152 H44 L28 76 Z" fill="#BFD5DC" stroke="#3C6875" stroke-width="1.8" stroke-linejoin="round"/>'
             '<path id="well-plate-body" d="M28 62 L58 32 H200 L214 58 L184 142 H44 Z" fill="#E8F4F7" stroke="#3C6875" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M35 62 L61 37 H196 L207 58 L180 136 H49 Z" fill="#F5FBFD" stroke="#9BBBC4" stroke-width="1.1"/>'
             '<g id="well-plate-wells">' + ''.join(
                 f'<ellipse id="well-plate-{r}-{c}" cx="{63+c*10.9-r*1.9:.1f}" cy="{52+r*10.2:.1f}" rx="3.7" ry="2.7" '
                 f'fill="{("#6AC3DB" if (r+c)%3==0 else "#9FD5E3" if (r+c)%2==0 else "#DCEEF3")}" stroke="#3F7080" stroke-width="0.9"/>'
                 for r in range(8) for c in range(12)
             ) + '</g>', "wp96")),

        (entry("cell-culture-flask", "细胞培养瓶", "Cell culture flask", ["T flask", "tissue culture flask", "培养瓶"], "labware",
               ["culture-flask-body", "culture-flask-neck", "culture-flask-cap", "culture-flask-medium"], {"left": [22, 102], "right": [214, 102]}, liquid, ["side"]),
         svg('<ellipse cx="144" cy="158" rx="68" ry="6" fill="#9BB3BC" fill-opacity="0.26"/>'
             '<path id="culture-flask-body" d="M104 50 H198 Q214 50 214 66 V138 Q214 154 198 154 H108 Q96 154 96 142 V66 Q96 54 104 50 Z" fill="#E4F4F8" fill-opacity="0.58" stroke="#3D788C" stroke-width="2.1"/>'
             '<path id="culture-flask-neck" d="M56 66 H90 L106 78 V124 L90 136 H56 Z" fill="#E9F7FA" fill-opacity="0.62" stroke="#3D788C" stroke-width="2.1" stroke-linejoin="round"/>'
             '<path id="culture-flask-medium" d="M100 112 Q155 104 210 112 V138 Q210 150 198 150 H108 Q100 150 100 142 Z" fill="#EB8F9A" fill-opacity="0.74" stroke="#C45E6C" stroke-width="1.4"/>'
             '<path d="M102 112 Q155 117 208 112" fill="none" stroke="#FAD0D6" stroke-width="2.2" opacity="0.8"/>'
             '<rect id="culture-flask-cap" x="20" y="62" width="37" height="46" rx="5.5" fill="#3C8EA3" stroke="#246173" stroke-width="2"/>'
             '<path d="M26 70 H51 M26 78 H51 M26 86 H51 M26 94 H51 M26 102 H51" fill="none" stroke="#9ED8E6" stroke-width="1.5" opacity="0.65"/>'
             '<path d="M114 62 H194" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity="0.76"/>'
             '<path d="M126 78 H144 M126 90 H138 M126 102 H144" fill="none" stroke="#3D7587" stroke-width="1.3" opacity="0.7"/>', "ccf")),

        (entry("serological-pipette", "血清移液管", "Serological pipette", ["graduated pipette", "serological pipette", "刻度移液管"], "labware",
               ["serological-body", "serological-graduations", "serological-tip"], {"left": [16, 90], "right": [224, 90]}, common, ["side"]),
         svg('<path id="serological-body" d="M30 78 H186 L202 85 V95 L186 102 H30 Z" fill="#E4F5F8" fill-opacity="0.62" stroke="#3D788C" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M122 80 H185 L200 86.5 V93.5 L185 100 H122 Z" fill="#52BAD8" fill-opacity="0.68"/>'
             '<rect x="33" y="80" width="150" height="4.5" fill="#FFFFFF" fill-opacity="0.62"/>'
             '<path id="serological-graduations" d="M52 79 V90 M64 79 V95 M76 79 V90 M88 79 V95 M100 79 V90 M112 79 V95 M124 79 V90 M136 79 V95 M148 79 V90 M160 79 V95 M172 79 V90" fill="none" stroke="#2D6273" stroke-width="1.4"/>'
             '<path id="serological-tip" d="M202 85.5 L225 89 V91 L202 94.5 Z" fill="#EBF8FA" stroke="#3D788C" stroke-width="1.6" stroke-linejoin="round"/>'
             '<rect id="serological-plug" x="16" y="81" width="16" height="18" rx="3.5" fill="#DF6E80" stroke="#9B3E4E" stroke-width="1.7"/>'
             '<rect x="31" y="78" width="10" height="24" rx="1" fill="#F2E2C4" stroke="#B39869" stroke-width="1.1"/>', "ser")),

        (entry("syringe", "注射器", "Syringe", ["syringe", "injection", "注射器"], "labware",
               ["syringe-barrel", "syringe-plunger", "syringe-needle", "syringe-graduations"], {"left": [18, 90], "right": [226, 90]}, common, ["side"]),
         svg('<path id="syringe-plunger" d="M22 83 H84 V97 H22 Z M18 68 H24 V112 H18 Z" fill="#C4D6DC" stroke="#45616B" stroke-width="1.8" stroke-linejoin="round"/>'
             '<rect id="syringe-barrel" x="64" y="65" width="104" height="50" rx="4" fill="#E5F5F8" fill-opacity="0.62" stroke="#3D788C" stroke-width="2.1"/>'
             '<rect x="61" y="56" width="7" height="68" rx="2.5" fill="#D5E8EE" stroke="#3D788C" stroke-width="1.8"/>'
             '<rect x="82" y="68" width="11" height="44" rx="2" fill="#354F59" stroke="#1E3138" stroke-width="1.4"/>'
             '<rect id="syringe-liquid" x="93" y="69" width="72" height="42" fill="#5CC0DF" fill-opacity="0.72"/>'
             '<rect x="68" y="69" width="96" height="9" fill="#FFFFFF" fill-opacity="0.58"/>'
             '<path id="syringe-graduations" d="M82 66 V79 M94 66 V75 M106 66 V79 M118 66 V75 M130 66 V79 M142 66 V75 M154 66 V79" fill="none" stroke="#2D6273" stroke-width="1.4"/>'
             '<rect x="168" y="80" width="12" height="20" rx="2" fill="#4E95A8" stroke="#2D6575" stroke-width="1.6"/>'
             '<path id="syringe-needle" d="M180 87.5 H220 L227 90 L220 92.5 H180 Z" fill="#CEDCE0" stroke="#516A73" stroke-width="1.4" stroke-linejoin="round"/>', "syr")),

        (entry("dropper-bottle", "滴瓶", "Dropper bottle", ["dropper", "dropping bottle", "滴瓶"], "labware",
               ["dropper-bulb", "dropper-cap", "dropper-body", "dropper-liquid"], {"top": [120, 10], "bottom": [120, 166]}, liquid),
         svg('<ellipse cx="120" cy="167" rx="54" ry="5.5" fill="#9BB3BC" fill-opacity="0.28"/>'
             '<path id="dropper-body" d="M84 74 H156 Q172 78 172 96 V148 Q172 164 156 165 H84 Q68 164 68 148 V96 Q68 78 84 74 Z" fill="#E4F4F8" fill-opacity="0.58" stroke="#3D788C" stroke-width="2.1"/>'
             '<path d="M84 77 H96 V161 H84 Q72 160 72 148 V96 Q72 80 84 77 Z" fill="#FFFFFF" fill-opacity="0.46"/>'
             '<path id="dropper-liquid" d="M71 112 Q120 119 169 112 V148 Q169 161 156 162 H84 Q71 161 71 148 Z" fill="#A86EBA" fill-opacity="0.78" stroke="#7E4891" stroke-width="1.4"/>'
             '<ellipse cx="120" cy="112" rx="49" ry="6" fill="#D5A6E3" fill-opacity="0.86" stroke="#87509B" stroke-width="1.2"/>'
             '<path d="M115 74 V142 L118 152 H122 L125 142 V74 Z" fill="#F2FBFD" fill-opacity="0.65" stroke="#5B92A3" stroke-width="1.3"/>'
             '<rect id="dropper-cap" x="88" y="51" width="64" height="24" rx="5" fill="#6398A6" stroke="#396673" stroke-width="2"/>'
             '<path d="M97 54 V72 M108 54 V72 M120 54 V72 M132 54 V72 M143 54 V72" fill="none" stroke="#B6DFE8" stroke-width="1.4" opacity="0.65"/>'
             '<path id="dropper-bulb" d="M96 32 C96 14 106 10 120 10 C134 10 144 14 144 32 C144 44 136 50 132 52 H108 C104 50 96 44 96 32 Z" fill="#435E68" stroke="#263A42" stroke-width="2"/>'
             '<path d="M104 20 C102 28 103 38 108 45" fill="none" stroke="#85A4B0" stroke-width="3" stroke-linecap="round" opacity="0.6"/>'
             '<path d="M78 90 V148" fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" opacity="0.74"/>', "drp")),

        (entry("pipette-tip-rack", "吸头盒", "Pipette tip rack", ["tip box", "pipette tips", "吸头盒"], "labware",
               ["tip-rack-base", "tip-rack-lid", "pipette-tips"], {"top": [120, 28], "bottom": [120, 160]}, common, ["perspective"]),
         svg('<ellipse cx="120" cy="162" rx="76" ry="6.5" fill="#9BB3BC" fill-opacity="0.28"/>'
             '<path id="tip-rack-base" d="M44 82 H196 L186 158 Q185 162 179 162 H61 Q55 162 54 158 Z" fill="#DCE9EE" stroke="#3D6573" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M48 86 H192 L189 102 H51 Z" fill="#3E8BA1" stroke="#286375" stroke-width="1.5"/>'
             '<path d="M52 104 H188 L180 156 H60 Z" fill="#EEF6F8" fill-opacity="0.72"/>'
             '<g id="pipette-tips">' + ''.join(
                 f'<path id="pipette-tip-{r}-{c}" d="M{64+c*24} {88+r*18} h10 l-3.2 21 h-3.6 Z" fill="#E8F7FA" stroke="#4D8A9C" stroke-width="1.2"/>'
                 f'<ellipse cx="{69+c*24}" cy="{88+r*18}" rx="5" ry="2.2" fill="#F7CE68" stroke="#B38320" stroke-width="1"/>'
                 for r in range(3) for c in range(5)
             ) + '</g>'
             '<path id="tip-rack-lid" d="M46 66 L68 28 H184 L200 54 L182 84 H62 Z" fill="#DDF2F7" fill-opacity="0.54" stroke="#3D788C" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M72 34 H178" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" opacity="0.76"/>', "ptrk")),
    ]
