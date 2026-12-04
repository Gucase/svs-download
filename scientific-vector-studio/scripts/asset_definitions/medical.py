"""High-detail generic anatomy and medical vectors authored for SVS."""


def assets(entry, svg):
    common = ["fill_colors", "stroke_color", "uniform_scale", "rotation"]
    return [
        (entry("human-heart", "心脏", "Human heart", ["heart", "cardiac", "心脏"], "medical",
               ["heart-body", "heart-aorta", "heart-pulmonary-vessels", "heart-coronary-vessels"], {"top": [126, 16], "bottom": [124, 168]}, common, ["anterior"]),
         svg('<ellipse cx="122" cy="168" rx="44" ry="6" fill="#9E7378" fill-opacity="0.22"/>'
             # Superior & inferior vena cava (anatomical right side = viewer left)
             '<path d="M84 24 H98 V74 H84 Z" fill="#4E7EA8" stroke="#2D5273" stroke-width="1.8" stroke-linejoin="round"/>'
             '<path d="M87 26 H91 V70 H87 Z" fill="#8BB7DC" fill-opacity="0.55"/>'
             '<path d="M86 126 H98 V158 H86 Z" fill="#4E7EA8" stroke="#2D5273" stroke-width="1.8"/>'
             # Aortic arch with brachiocephalic, left common carotid & left subclavian branches
             '<path id="heart-aorta" d="M114 78 C110 48 112 24 134 22 C154 20 164 38 158 64 L144 64 C147 46 143 36 134 36 C125 36 124 48 126 78 Z" fill="#C94550" stroke="#852630" stroke-width="1.9" stroke-linejoin="round"/>'
             '<path d="M120 26 V12 H127 V24 M133 22 V10 H139 V22 M145 24 V13 H151 V28" fill="#C94550" stroke="#852630" stroke-width="1.5" stroke-linejoin="round"/>'
             '<path d="M118 46 C118 32 126 27 137 27" fill="none" stroke="#F09AA2" stroke-width="2.4" stroke-linecap="round" opacity="0.65"/>'
             # Pulmonary trunk & right/left pulmonary arteries
             '<path id="heart-pulmonary-vessels" d="M108 82 C110 62 120 50 144 48 L174 52 L172 64 L144 60 C130 61 124 70 123 84 Z M114 58 L72 52 L70 62 L110 68 Z" fill="#5A8AB5" stroke="#31587A" stroke-width="1.8" stroke-linejoin="round"/>'
             '<path d="M122 57 Q142 52 166 56" fill="none" stroke="#9BC4E6" stroke-width="2" stroke-linecap="round" opacity="0.62"/>'
             # Pulmonary veins (right viewer side)
             '<path d="M164 76 L186 72 L188 80 L166 84 Z M164 89 L186 89 L186 97 L164 97 Z" fill="#D15B65" stroke="#8C313A" stroke-width="1.5"/>'
             # Main myocardium silhouette (anatomical apex pointing down-right)
             '<path id="heart-body" d="M96 58 C72 62 58 84 64 110 C70 136 96 154 128 166 C146 160 168 142 174 114 C180 88 168 62 146 60 C130 58 112 55 96 58 Z" fill="#D4535E" stroke="#872A34" stroke-width="2.2" stroke-linejoin="round"/>'
             # Volumetric shading & atrial/ventricular contour cues
             '<path d="M74 84 C68 104 78 128 102 145 C86 130 80 108 86 86 C90 72 102 64 116 62 C92 62 78 70 74 84 Z" fill="#EB858E" fill-opacity="0.58"/>'
             '<path d="M158 72 C170 90 168 122 144 148 C138 154 132 160 128 162 C148 154 166 136 171 112 C175 94 168 78 158 72 Z" fill="#9E2D38" fill-opacity="0.38"/>'
             # Right & left auricles (atria caps)
             '<path d="M94 58 C78 60 66 72 68 88 C78 92 94 88 102 78 Z" fill="#C44854" stroke="#852933" stroke-width="1.4"/>'
             '<path d="M148 60 C162 62 172 74 168 88 C158 90 146 86 142 76 Z" fill="#DF6A74" stroke="#8C323B" stroke-width="1.4"/>'
             # Coronary arteries & veins branching across anterior interventricular sulcus
             '<g id="heart-coronary-vessels" fill="none" stroke-linecap="round">'
             '<path d="M120 78 C114 96 118 122 126 154 M117 98 C102 104 88 114 78 126 M119 116 C136 120 150 128 159 138 M124 88 C140 90 156 96 166 106" stroke="#E83B48" stroke-width="2.6"/>'
             '<path d="M123 80 C118 98 122 122 129 152 M121 102 C106 108 94 117 85 128" stroke="#4575A3" stroke-width="1.6" opacity="0.88"/>'
             '</g>'
             '<path d="M84 96 C82 110 88 124 98 134" fill="none" stroke="#F8C2C7" stroke-width="3" stroke-linecap="round" opacity="0.52"/>', "hrt")),

        (entry("human-lungs", "肺", "Human lungs", ["lungs", "respiratory", "肺"], "medical",
               ["lungs-left", "lungs-right", "lungs-trachea", "lungs-bronchi"], {"top": [120, 12], "bottom": [120, 164]}, common, ["anterior"]),
         svg('<path id="lungs-trachea" d="M111 12 H129 V72 H111 Z" fill="#9BCED8" stroke="#447B87" stroke-width="1.8"/>'
             '<path d="M112 20 H128 M112 28 H128 M112 36 H128 M112 44 H128 M112 52 H128 M112 60 H128" fill="none" stroke="#E3F5F8" stroke-width="2.2" opacity="0.85"/>'
             '<path id="lungs-left" d="M107 52 C82 36 52 54 42 86 C32 118 40 156 76 161 C96 163 108 148 109 124 Z" fill="#EFA0AC" stroke="#A65060" stroke-width="2.1" stroke-linejoin="round"/>'
             '<path d="M52 84 C58 62 78 50 96 55 C80 56 64 70 58 92 C52 114 56 138 72 152 C52 146 44 114 52 84 Z" fill="#F9CDD4" fill-opacity="0.58"/>'
             '<path id="lungs-right" d="M133 52 C158 36 188 54 198 86 C208 118 200 156 164 161 C144 163 132 148 131 124 Z" fill="#EFA0AC" stroke="#A65060" stroke-width="2.1" stroke-linejoin="round"/>'
             '<path d="M188 84 C196 114 188 146 168 152 C182 138 186 114 180 92 C174 70 160 56 144 55 C162 50 182 62 188 84 Z" fill="#C97080" fill-opacity="0.32"/>'
             '<path id="lungs-lobes" d="M44 100 Q75 90 107 104 M48 128 Q78 120 106 130 M133 114 Q165 104 197 116" fill="none" stroke="#BD6274" stroke-width="1.6" stroke-dasharray="5 3"/>'
             '<path id="lungs-bronchi" d="M120 68 V82 L88 104 M120 82 L152 104 M98 98 L76 92 M92 102 L72 126 M84 112 L94 134 M142 98 L164 92 M148 102 L168 126 M156 112 L146 134" fill="none" stroke="#538D9B" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M120 70 V82 L88 104 M120 82 L152 104" fill="none" stroke="#BCE4EC" stroke-width="1.3" stroke-linecap="round" opacity="0.72"/>', "lng")),

        (entry("human-liver", "肝脏", "Human liver", ["liver", "hepatic", "肝脏"], "medical",
               ["liver-body", "liver-lobes", "liver-gallbladder", "liver-vessels"], {"center": [120, 92], "hilum": [126, 114]}, common, ["anterior"]),
         svg('<ellipse cx="118" cy="158" rx="76" ry="7" fill="#8C5954" fill-opacity="0.22"/>'
             '<path id="liver-gallbladder" d="M124 108 C138 112 144 134 136 150 C131 159 120 156 118 144 C116 132 118 118 124 108 Z" fill="#63A350" stroke="#3B6E2C" stroke-width="1.9"/>'
             '<ellipse cx="126" cy="136" rx="4" ry="8" fill="#A6DA94" fill-opacity="0.6"/>'
             '<path id="liver-body" d="M30 88 C30 48 64 32 116 28 C166 24 206 46 208 78 C210 104 186 122 152 134 C116 146 72 152 46 132 C34 122 30 106 30 88 Z" fill="#A84A44" stroke="#6E2A25" stroke-width="2.2" stroke-linejoin="round"/>'
             '<path d="M40 86 C42 54 72 38 116 35 C154 32 184 44 194 64 C172 48 136 42 98 50 C66 56 48 72 40 86 Z" fill="#D47670" fill-opacity="0.52"/>'
             '<path d="M198 76 C198 100 176 116 144 128 C110 140 72 144 50 128 C78 136 114 130 148 118 C176 108 192 94 198 76 Z" fill="#752C27" fill-opacity="0.4"/>'
             '<path id="liver-lobes" d="M132 30 C124 62 126 98 134 134" fill="none" stroke="#E0B6B0" stroke-width="2.8" stroke-linecap="round" opacity="0.72"/>'
             '<path id="liver-vessels" d="M128 108 C108 98 86 98 68 104 M128 108 C148 94 170 88 188 92 M102 100 L86 80 M154 94 L168 74" fill="none" stroke="#5E7FB0" stroke-width="3.6" stroke-linecap="round" opacity="0.82"/>', "liv")),

        (entry("human-kidney", "肾脏", "Human kidney", ["kidney", "renal", "肾脏"], "medical",
               ["kidney-cortex", "kidney-medulla", "kidney-pelvis", "kidney-ureter", "kidney-vessels"], {"hilum": [144, 91], "ureter": [158, 166]}, common, ["section"]),
         svg('<g id="kidney-vessels">'
             '<line id="kidney-artery" x1="146" y1="79" x2="206" y2="79" stroke="#D14B55" stroke-width="7.5" stroke-linecap="round"/>'
             '<line x1="148" y1="77.2" x2="202" y2="77.2" stroke="#F49EA5" stroke-width="1.6" stroke-linecap="round" opacity="0.65"/>'
             '<line id="kidney-vein" x1="146" y1="94" x2="206" y2="94" stroke="#4D7BA8" stroke-width="7.5" stroke-linecap="round"/>'
             '<line x1="148" y1="92.2" x2="202" y2="92.2" stroke="#96BCE0" stroke-width="1.6" stroke-linecap="round" opacity="0.65"/>'
             '</g>'
             '<path id="kidney-ureter" d="M138 112 C148 130 154 148 158 168" fill="none" stroke="#E6BF7A" stroke-width="7.5" stroke-linecap="round"/>'
             '<path d="M138 112 C148 130 154 148 158 168" fill="none" stroke="#B38944" stroke-width="1.4" stroke-dasharray="1 0" opacity="0.4"/>'
             '<path id="kidney-cortex" d="M114 22 C66 16 36 52 36 92 C36 134 68 166 112 154 C136 148 144 128 142 110 C140 96 154 88 160 76 C166 44 144 26 114 22 Z" fill="#C45D6A" stroke="#7E313D" stroke-width="2.2" stroke-linejoin="round"/>'
             '<path id="kidney-medulla" d="M110 34 C74 30 49 58 49 92 C49 126 74 150 108 142 C126 138 130 120 128 104 C126 90 140 82 145 72 C148 48 132 36 110 34 Z" fill="#E8A2AA" stroke="#AE525F" stroke-width="1.5"/>'
             # Renal pyramids
             '<g fill="#BD5563" stroke="#8F3643" stroke-width="1.2">'
             '<path d="M74 52 Q86 42 98 52 L92 74 Q86 77 80 74 Z"/>'
             '<path d="M56 80 Q56 66 68 62 L82 80 Q80 88 74 90 Z"/>'
             '<path d="M58 112 Q54 98 62 90 L82 96 Q82 104 76 110 Z"/>'
             '<path d="M74 134 Q64 124 68 114 L88 108 Q92 116 90 124 Z"/>'
             '<path d="M104 48 Q118 42 128 52 L116 74 Q108 75 104 70 Z"/>'
             '</g>'
             '<path id="kidney-pelvis" d="M90 78 L108 82 L118 72 L146 84 C138 96 138 108 142 118 L128 122 C120 108 110 104 92 108 L98 96 L84 90 Z" fill="#F2CE91" stroke="#B08440" stroke-width="1.6" stroke-linejoin="round"/>', "kid")),

        (entry("human-brain", "大脑", "Human brain", ["brain", "cerebral", "大脑"], "medical",
               ["brain-cerebrum", "brain-sulci", "brain-cerebellum", "brain-stem"], {"center": [120, 84], "stem": [138, 164]}, common, ["lateral"]),
         svg('<path id="brain-stem" d="M122 124 C138 128 144 146 146 164 L131 169 C124 156 120 142 122 124 Z" fill="#C491B8" stroke="#7A4F72" stroke-width="1.9" stroke-linejoin="round"/>'
             '<path id="brain-cerebellum" d="M142 118 C172 112 192 124 188 142 C184 156 154 156 140 144 C134 138 136 124 142 118 Z" fill="#B57EAC" stroke="#704569" stroke-width="1.9"/>'
             '<path d="M144 128 Q166 124 184 132 M142 136 Q165 133 182 140 M146 144 Q164 143 176 147" fill="none" stroke="#85557D" stroke-width="1.5" stroke-linecap="round"/>'
             '<path id="brain-cerebrum" d="M44 102 C30 88 34 64 48 54 C54 34 74 26 94 28 C108 18 134 18 150 28 C174 26 192 42 196 62 C210 74 206 100 192 112 C188 126 170 134 152 130 C138 138 118 138 104 130 C86 140 62 134 52 120 C44 114 42 108 44 102 Z" fill="#D9A8CE" stroke="#7E5277" stroke-width="2.2" stroke-linejoin="round"/>'
             '<path d="M52 88 C46 66 64 42 96 36 C122 30 154 34 176 48 C152 40 120 40 94 48 C68 56 58 72 52 88 Z" fill="#F0D2E9" fill-opacity="0.6"/>'
             '<path id="brain-sulci" d="M62 56 C76 48 88 54 92 66 M106 36 C96 52 104 66 118 68 M136 36 C152 44 152 60 142 70 M168 48 C154 62 162 76 178 80 M54 86 C72 76 86 82 94 94 M100 84 C118 72 132 82 136 96 M142 94 C160 82 178 88 188 98 M68 112 C86 100 102 106 112 118 M118 112 C136 102 154 106 164 118 M84 68 C78 82 88 96 104 94" fill="none" stroke="#96658F" stroke-width="2.6" stroke-linecap="round"/>', "brn")),

        (entry("human-stomach", "胃", "Human stomach", ["stomach", "gastric", "胃"], "medical",
               ["stomach-body", "stomach-esophagus", "stomach-duodenum", "stomach-folds"], {"top": [126, 14], "outlet": [186, 142]}, common, ["anterior"]),
         svg('<path id="stomach-esophagus" d="M114 14 H132 C132 38 136 54 142 66 L124 68 C118 54 114 38 114 14 Z" fill="#DA8985" stroke="#964C49" stroke-width="1.9" stroke-linejoin="round"/>'
             '<path id="stomach-duodenum" d="M158 136 C176 148 192 146 202 134 L192 124 C184 132 174 132 164 124 Z" fill="#DA8985" stroke="#964C49" stroke-width="1.9" stroke-linejoin="round"/>'
             '<path id="stomach-body" d="M126 56 C102 42 76 58 72 86 C68 110 74 128 66 140 C98 166 146 156 172 132 C190 114 188 82 166 70 C150 62 138 62 126 56 Z" fill="#E89E99" stroke="#994E4B" stroke-width="2.2" stroke-linejoin="round"/>'
             '<path d="M84 82 C88 62 108 54 124 62 C106 62 94 74 90 92 C86 112 92 130 82 142 C72 132 78 104 84 82 Z" fill="#F8C8C4" fill-opacity="0.58"/>'
             '<path d="M174 86 C182 104 174 126 152 142 C134 152 108 156 88 148 C116 148 144 138 162 120 C174 108 176 96 174 86 Z" fill="#BA6965" fill-opacity="0.35"/>'
             '<path id="stomach-folds" d="M96 80 Q124 72 152 84 M90 98 Q124 88 158 102 M88 116 Q122 106 154 118 M98 132 Q122 126 144 132" fill="none" stroke="#BA6763" stroke-width="2.4" stroke-linecap="round" opacity="0.78"/>', "stm")),

        (entry("blood-vessel-section", "血管剖面", "Blood vessel section", ["artery", "blood vessel", "血管"], "medical",
               ["vessel-adventitia", "vessel-media", "vessel-intima", "vessel-lumen", "blood-cells"], {"center": [120, 90], "lumen": [120, 90]}, common, ["cross-section"]),
         svg('<ellipse cx="120" cy="158" rx="82" ry="7" fill="#9E6E70" fill-opacity="0.22"/>'
             '<ellipse id="vessel-adventitia" cx="120" cy="90" rx="92" ry="65" fill="#CF6B6E" stroke="#85383D" stroke-width="2.2"/>'
             '<ellipse id="vessel-media" cx="120" cy="90" rx="75" ry="52" fill="#E69496" stroke="#A64D52" stroke-width="1.8"/>'
             '<ellipse cx="120" cy="90" rx="64" ry="44" fill="none" stroke="#C96F73" stroke-width="1.2" stroke-dasharray="6 4" opacity="0.65"/>'
             '<ellipse id="vessel-intima" cx="120" cy="90" rx="56" ry="38" fill="#F5C0BE" stroke="#C46C6A" stroke-width="1.6"/>'
             '<ellipse id="vessel-lumen" cx="120" cy="90" rx="46" ry="30" fill="#FCECE9" stroke="#D48B88" stroke-width="1.4"/>'
             '<path d="M58 56 A78 54 0 0 1 160 44" fill="none" stroke="#F8C8C8" stroke-width="3.2" stroke-linecap="round" opacity="0.5"/>'
             '<g id="blood-cells">'
             '<ellipse id="blood-cell-1" cx="96" cy="82" rx="11.5" ry="7.6" fill="#D13F4A" stroke="#8C222B" stroke-width="1.4" transform="rotate(-12 96 82)"/>'
             '<ellipse id="blood-cell-center-1" cx="96" cy="82" rx="4.8" ry="2.8" fill="#F2949B" transform="rotate(-12 96 82)"/>'
             '<ellipse id="blood-cell-2" cx="124" cy="102" rx="11.5" ry="7.6" fill="#D13F4A" stroke="#8C222B" stroke-width="1.4" transform="rotate(14 124 102)"/>'
             '<ellipse id="blood-cell-center-2" cx="124" cy="102" rx="4.8" ry="2.8" fill="#F2949B" transform="rotate(14 124 102)"/>'
             '<ellipse id="blood-cell-3" cx="146" cy="79" rx="11" ry="7.2" fill="#D13F4A" stroke="#8C222B" stroke-width="1.4" transform="rotate(-8 146 79)"/>'
             '<ellipse id="blood-cell-center-3" cx="146" cy="79" rx="4.5" ry="2.6" fill="#F2949B" transform="rotate(-8 146 79)"/>'
             '<circle cx="114" cy="76" r="5.5" fill="#DCE9F5" stroke="#6E92B5" stroke-width="1.2"/><circle cx="113" cy="76.5" r="2.8" fill="#84A7C9"/>'
             '</g>', "bvs")),

        (entry("skin-layers", "皮肤分层", "Skin layers", ["skin tissue", "epidermis dermis", "皮肤"], "medical",
               ["skin-epidermis", "skin-dermis", "skin-hypodermis", "skin-hair-follicle", "skin-vessel"], {"top": [120, 26], "bottom": [120, 164]}, common, ["section"]),
         svg('<rect id="skin-hypodermis" x="22" y="122" width="196" height="42" rx="3" fill="#F5DC93" stroke="#B8943B" stroke-width="1.9"/>'
             '<g id="skin-fat-cells">' + ''.join(
                 f'<circle id="skin-fat-{i+1}" cx="{x}" cy="{y}" r="{r}" fill="#FCEBB8" stroke="#CCA74C" stroke-width="1.3"/>'
                 for i, (x, y, r) in enumerate([(42,140,11),(68,146,10),(142,138,11),(166,146,11),(194,141,11),(120,152,8.5)])
             ) + '</g>'
             '<rect id="skin-dermis" x="22" y="64" width="196" height="58" fill="#F4C7B8" stroke="#BF7F6F" stroke-width="1.9"/>'
             '<path d="M32 82 Q70 76 110 84 M136 86 Q172 78 206 88 M34 104 Q76 98 118 106 M140 108 Q176 102 206 108" fill="none" stroke="#E0A594" stroke-width="1.5" opacity="0.65"/>'
             '<path id="skin-epidermis" d="M22 40 Q46 28 70 38 Q94 48 118 36 Q142 26 166 38 Q190 48 218 34 V66 Q190 72 166 64 Q142 56 118 66 Q94 74 70 64 Q46 56 22 66 Z" fill="#E3A492" stroke="#A66454" stroke-width="1.9"/>'
             '<path d="M22 40 Q46 28 70 38 Q94 48 118 36 Q142 26 166 38 Q190 48 218 34 V44 Q190 54 166 45 Q142 35 118 45 Q94 55 70 45 Q46 37 22 48 Z" fill="#CC8876" fill-opacity="0.55"/>'
             '<path id="skin-sebaceous" d="M100 76 C118 68 132 76 130 88 C128 98 114 102 102 94 Z" fill="#ECC970" stroke="#A88530" stroke-width="1.5"/>'
             '<path id="skin-hair-follicle" d="M84 56 C90 92 94 126 102 146 C108 156 122 152 120 138 C114 114 106 86 100 54 Z" fill="#EBC5B0" stroke="#9C604D" stroke-width="1.8"/>'
             '<ellipse id="skin-hair-bulb" cx="111" cy="142" rx="11" ry="9" fill="#D48B74" stroke="#945643" stroke-width="1.4"/>'
             '<path id="skin-hair-shaft" d="M80 18 C86 58 96 104 108 138" fill="none" stroke="#5A3C31" stroke-width="5.5" stroke-linecap="round"/>'
             '<path d="M79 20 C85 58 94 100 105 132" fill="none" stroke="#8C685A" stroke-width="1.4" stroke-linecap="round" opacity="0.6"/>'
             '<path id="skin-vessel" d="M32 144 C64 132 94 146 128 140 C158 134 184 146 208 138" fill="none" stroke="#CF4652" stroke-width="4.2" stroke-linecap="round"/>'
             '<path d="M32 150 C66 138 96 152 130 146 C160 140 186 152 208 144" fill="none" stroke="#4D7BA8" stroke-width="3.2" stroke-linecap="round" opacity="0.85"/>', "skn")),
    ]
