"""High-detail generic cell and molecular biology vectors authored for SVS."""


def assets(entry, svg):
    common = ["fill_colors", "stroke_color", "uniform_scale", "rotation"]
    return [
        (entry("animal-cell", "动物细胞", "Animal cell", ["eukaryotic cell", "mammalian cell", "动物细胞"], "biology",
               ["animal-cell-membrane", "animal-cell-nucleus", "animal-cell-mitochondria", "animal-cell-er"], {"center": [120, 91], "membrane": [208, 91]}, common),
         svg('<ellipse cx="122" cy="160" rx="74" ry="8" fill="#B894A2" fill-opacity="0.22"/>'
             '<path id="animal-cell-membrane" d="M30 92 C26 52 62 24 116 22 C172 20 210 46 211 91 C212 136 174 160 120 160 C66 160 33 134 30 92 Z" fill="#F4C7D6" stroke="#9C4E6C" stroke-width="2.4"/>'
             '<path d="M38 92 C35 58 67 32 116 30 C166 28 202 52 203 91 C204 130 169 152 120 152 C71 152 41 128 38 92 Z" fill="#FCE5ED" stroke="#D990AA" stroke-width="1.3"/>'
             '<path d="M46 76 C54 48 86 34 126 35" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity="0.62"/>'
             # Rough ER concentric folds wrapping nucleus
             '<path id="animal-cell-er" d="M74 114 C86 130 108 138 134 135 C154 133 166 121 170 108 M78 125 C94 142 118 147 142 142 C158 139 170 129 176 118 M75 68 C82 50 102 41 128 42 C148 43 163 51 169 64" fill="none" stroke="#5E95BC" stroke-width="3.2" stroke-linecap="round"/>'
             '<g fill="#3E6E91">' + ''.join(
                 f'<circle cx="{x}" cy="{y}" r="1.7"/>' for x, y in
                 [(82,120),(95,131),(112,137),(130,136),(148,133),(162,123),(88,133),(106,143),(126,145),(146,141),(84,56),(102,44),(124,42),(146,46),(161,55)]
             ) + '</g>'
             # Golgi apparatus stacked cisternae
             '<path d="M48 104 Q60 95 72 106 M46 113 Q60 104 74 115 M50 122 Q62 114 73 123" fill="none" stroke="#78B49B" stroke-width="3" stroke-linecap="round"/>'
             '<circle cx="44" cy="109" r="2.4" fill="#78B49B"/><circle cx="76" cy="119" r="2.4" fill="#78B49B"/>'
             # Nucleus with double envelope, nucleolus, chromatin & pores
             '<ellipse id="animal-cell-nucleus" cx="121" cy="88" rx="37" ry="31" fill="#A67EC2" stroke="#694684" stroke-width="2.2"/>'
             '<ellipse cx="121" cy="88" rx="32" ry="26" fill="#C7AAD9" stroke="#8A64A6" stroke-width="1.2"/>'
             '<path d="M97 78 Q109 68 122 76 M99 98 Q112 108 126 99 M133 70 Q145 77 146 90" fill="none" stroke="#8C67A8" stroke-width="2.1" stroke-linecap="round" opacity="0.72"/>'
             '<circle id="animal-cell-nucleolus" cx="129" cy="85" r="11.5" fill="#774E96" stroke="#54336E" stroke-width="1.5"/>'
             '<circle cx="125.5" cy="81.5" r="3.5" fill="#B893D1" opacity="0.6"/>'
             '<g fill="#5C3B75"><circle cx="121" cy="57" r="2.1"/><circle cx="150" cy="70" r="2.1"/><circle cx="155" cy="98" r="2.1"/><circle cx="126" cy="118" r="2.1"/><circle cx="92" cy="108" r="2.1"/><circle cx="88" cy="77" r="2.1"/></g>'
             # Mitochondria with inner cristae
             '<g id="animal-cell-mitochondria">'
             '<path id="animal-mito-1" d="M52 72 C56 58 76 54 86 64 C92 71 84 84 68 85 C56 85 50 79 52 72 Z" fill="#EC8D58" stroke="#A65328" stroke-width="1.6"/>'
             '<path d="M57 72 Q64 64 70 72 Q76 80 82 69" fill="none" stroke="#FCE0CC" stroke-width="1.6" stroke-linecap="round"/>'
             '<path id="animal-mito-2" d="M161 112 C169 98 188 99 194 111 C198 121 187 132 172 130 C161 128 156 120 161 112 Z" fill="#EC8D58" stroke="#A65328" stroke-width="1.6"/>'
             '<path d="M166 113 Q174 106 179 115 Q184 124 190 113" fill="none" stroke="#FCE0CC" stroke-width="1.6" stroke-linecap="round"/>'
             '</g>'
             # Centrosome & lysosomes/vesicles
             '<rect x="164" y="64" width="11" height="4.5" rx="1.5" fill="#E3B249" stroke="#9B721D" stroke-width="1" transform="rotate(-25 169 66)"/>'
             '<rect x="171" y="70" width="11" height="4.5" rx="1.5" fill="#E3B249" stroke="#9B721D" stroke-width="1" transform="rotate(62 176 72)"/>'
             '<g id="animal-cell-vesicles">'
             '<circle id="animal-vesicle-1" cx="59" cy="130" r="5.5" fill="#E884A0" stroke="#A64B66" stroke-width="1.2"/><circle cx="57.5" cy="128.5" r="1.6" fill="#FCE0E8"/>'
             '<circle id="animal-vesicle-2" cx="187" cy="83" r="5" fill="#E884A0" stroke="#A64B66" stroke-width="1.2"/><circle cx="185.5" cy="81.8" r="1.4" fill="#FCE0E8"/>'
             '<circle id="animal-vesicle-3" cx="93" cy="44" r="4.5" fill="#F0BE63" stroke="#AD7E28" stroke-width="1.1"/>'
             '</g>', "acell")),

        (entry("bacterial-cell", "细菌", "Bacterial cell", ["bacterium", "prokaryote", "细菌"], "biology",
               ["bacteria-envelope", "bacteria-nucleoid", "bacteria-ribosomes", "bacteria-flagellum"], {"left": [32, 90], "right": [186, 90], "flagellum": [224, 103]}, common, ["side"]),
         svg('<path id="bacteria-pili" d="M52 50 L36 33 M74 41 L66 22 M108 39 L106 20 M142 41 L150 22 M168 51 L184 36 M52 130 L38 148 M82 139 L76 158 M136 139 L144 158 M168 129 L182 146" fill="none" stroke="#3B8459" stroke-width="1.8" stroke-linecap="round"/>'
             '<path id="bacteria-flagellum" d="M184 90 C206 62 224 72 220 96 C216 118 196 122 204 142 C208 150 220 152 226 146" fill="none" stroke="#2D744A" stroke-width="3.2" stroke-linecap="round"/>'
             '<path d="M184 96 C202 82 214 96 208 112" fill="none" stroke="#4D9C6E" stroke-width="2" stroke-linecap="round" opacity="0.78"/>'
             '<path id="bacteria-envelope" d="M36 90 C36 52 58 40 84 40 H142 C168 40 186 52 186 90 C186 128 168 140 142 140 H84 C58 140 36 128 36 90 Z" fill="#7AC898" stroke="#2E754A" stroke-width="2.4"/>'
             '<path d="M43 90 C43 58 62 47 85 47 H141 C164 47 179 58 179 90 C179 122 164 133 141 133 H85 C62 133 43 122 43 90 Z" fill="#B2E2BF" stroke="#4F9B6C" stroke-width="1.6"/>'
             '<path id="bacteria-capsule" d="M49 90 C49 64 66 54 86 54 H140 C160 54 173 64 173 90 C173 116 160 126 140 126 H86 C66 126 49 116 49 90 Z" fill="#E3F5E7" stroke="#76B58B" stroke-width="1.2"/>'
             '<path d="M62 50 H150" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity="0.55"/>'
             '<path id="bacteria-nucleoid" d="M72 90 C78 68 96 68 102 90 C108 112 126 112 132 88 C138 66 154 68 158 88 C160 100 146 112 136 102 C124 90 112 72 96 86 C86 95 82 108 72 98" fill="none" stroke="#6E4E99" stroke-width="3.2" stroke-linecap="round"/>'
             '<circle cx="62" cy="88" r="8" fill="none" stroke="#C85D82" stroke-width="2.2"/>'
             '<g id="bacteria-ribosomes" fill="#DF6780" stroke="#9B3B50" stroke-width="0.8">'
             '<circle id="bacteria-ribo-1" cx="72" cy="68" r="3.2"/><circle id="bacteria-ribo-2" cx="92" cy="113" r="3.2"/><circle id="bacteria-ribo-3" cx="120" cy="64" r="3.2"/><circle id="bacteria-ribo-4" cx="150" cy="112" r="3.2"/><circle id="bacteria-ribo-5" cx="160" cy="68" r="3.2"/><circle cx="116" cy="114" r="2.8"/><circle cx="76" cy="110" r="2.8"/></g>', "bac")),

        (entry("plant-cell", "植物细胞", "Plant cell", ["plant cell", "植物细胞", "cell wall"], "biology",
               ["plant-cell-wall", "plant-cell-membrane", "plant-cell-vacuole", "plant-cell-nucleus", "plant-cell-chloroplasts"], {"center": [120, 90], "wall": [210, 90]}, common),
         svg('<path id="plant-cell-wall" d="M44 24 L192 22 L212 56 L202 152 L50 159 L28 124 Z" fill="#9BC97F" stroke="#477A34" stroke-width="2.6" stroke-linejoin="round"/>'
             '<path d="M50 31 L188 29 L204 59 L195 145 L55 151 L36 121 Z" fill="#C7E4AE" stroke="#689E4F" stroke-width="1.5" stroke-linejoin="round"/>'
             '<path id="plant-cell-membrane" d="M55 37 L184 35 L197 62 L189 139 L60 144 L44 118 Z" fill="#EDF7DF" stroke="#85B36A" stroke-width="1.3" stroke-linejoin="round"/>'
             # Plasmodesmata channels in wall
             '<path d="M116 23 V35 M124 23 V35 M204 96 L192 96 M203 104 L191 104 M118 144 V156 M34 80 L48 82" fill="none" stroke="#538A3E" stroke-width="1.6" opacity="0.72"/>'
             # Large central vacuole with soft specular sheen
             '<path id="plant-cell-vacuole" d="M92 48 C132 39 178 49 181 74 L178 121 C172 136 128 140 94 128 C78 121 76 96 82 72 C84 60 86 50 92 48 Z" fill="#9ED6E8" fill-opacity="0.76" stroke="#4B8CA3" stroke-width="1.8"/>'
             '<path d="M96 58 C122 51 156 54 169 66" fill="none" stroke="#E8F9FE" stroke-width="4" stroke-linecap="round" opacity="0.78"/>'
             # Nucleus with nucleolus
             '<ellipse id="plant-cell-nucleus" cx="73" cy="99" rx="20" ry="17" fill="#A882C2" stroke="#684582" stroke-width="1.8"/>'
             '<ellipse cx="73" cy="99" rx="16" ry="13.5" fill="#C6A9D9"/>'
             '<circle cx="77" cy="97" r="6" fill="#754D94"/>'
             # Chloroplasts with internal thylakoid grana stacks
             '<g id="plant-cell-chloroplasts">'
             '<ellipse id="plant-chloro-1" cx="74" cy="58" rx="16" ry="8.5" fill="#4CA160" stroke="#2D703E" stroke-width="1.5" transform="rotate(-14 74 58)"/>'
             '<path d="M64 60 H72 M71 57 H81 M78 55 H86" fill="none" stroke="#B7EBC1" stroke-width="1.6" stroke-linecap="round"/>'
             '<ellipse id="plant-chloro-2" cx="163" cy="48" rx="15" ry="8" fill="#4CA160" stroke="#2D703E" stroke-width="1.5" transform="rotate(10 163 48)"/>'
             '<path d="M153 46 H161 M160 49 H170 M166 51 H174" fill="none" stroke="#B7EBC1" stroke-width="1.6" stroke-linecap="round"/>'
             '<ellipse id="plant-chloro-3" cx="166" cy="133" rx="15" ry="8" fill="#4CA160" stroke="#2D703E" stroke-width="1.5" transform="rotate(-8 166 133)"/>'
             '<path d="M156 134 H164 M163 132 H173 M169 131 H176" fill="none" stroke="#B7EBC1" stroke-width="1.6" stroke-linecap="round"/>'
             '<ellipse id="plant-chloro-4" cx="71" cy="132" rx="14" ry="7.5" fill="#4CA160" stroke="#2D703E" stroke-width="1.5" transform="rotate(14 71 132)"/>'
             '<path d="M62 130 H70 M69 133 H78" fill="none" stroke="#B7EBC1" stroke-width="1.6" stroke-linecap="round"/>'
             '</g>'
             # Plant mitochondrion
             '<ellipse cx="118" cy="135" rx="10" ry="5.5" fill="#EB8D57" stroke="#A65428" stroke-width="1.3"/><path d="M112 135 Q116 132 120 136 Q123 138 125 134" fill="none" stroke="#FDE2CE" stroke-width="1.2"/>', "pcell")),

        (entry("cell-nucleus", "细胞核", "Cell nucleus", ["nucleus", "nuclear envelope", "细胞核"], "biology",
               ["nucleus-envelope", "nucleus-nucleolus", "nucleus-chromatin", "nucleus-pores"], {"center": [120, 90], "envelope": [198, 90]}, common),
         svg('<ellipse cx="120" cy="158" rx="68" ry="7" fill="#9E82B3" fill-opacity="0.22"/>'
             '<ellipse id="nucleus-envelope" cx="120" cy="90" rx="79" ry="63" fill="#9E77BC" stroke="#5E3C7A" stroke-width="2.4"/>'
             '<ellipse id="nucleus-inner-envelope" cx="120" cy="90" rx="70" ry="55" fill="#CEB9E0" stroke="#7E5A9B" stroke-width="1.8"/>'
             '<ellipse cx="116" cy="86" rx="62" ry="47" fill="#E1D2EE" fill-opacity="0.62"/>'
             '<path id="nucleus-chromatin" d="M62 76 C76 54 96 64 102 80 M64 106 C80 128 102 124 112 108 M142 54 C162 60 176 74 176 92 M148 124 C166 118 178 104 178 90 M84 54 C100 44 122 46 136 52 M88 128 C108 138 134 138 152 126" fill="none" stroke="#8561A3" stroke-width="2.8" stroke-linecap="round" opacity="0.72"/>'
             '<circle id="nucleus-nucleolus" cx="130" cy="89" r="24" fill="#795299" stroke="#51316C" stroke-width="2"/>'
             '<circle cx="126" cy="85" r="17" fill="#9269B3" fill-opacity="0.65"/>'
             '<circle cx="121" cy="79" r="6.5" fill="#C9AEE0" fill-opacity="0.62"/>'
             '<g id="nucleus-pores">' + ''.join(
                 f'<ellipse id="nucleus-pore-{i+1}" cx="{x}" cy="{y}" rx="4.2" ry="3.2" fill="#593873" stroke="#DFCCE8" stroke-width="1.1"/>'
                 for i, (x, y) in enumerate([(120,28),(164,40),(192,68),(194,104),(172,136),(132,151),(84,146),(52,122),(42,88),(56,54),(86,34)])
             ) + '</g>', "nuc")),

        (entry("mitochondrion", "线粒体", "Mitochondrion", ["mitochondria", "mitochondrion", "线粒体"], "biology",
               ["mitochondria-outer", "mitochondria-inner", "mitochondria-cristae"], {"left": [24, 90], "right": [216, 90]}, common, ["side"]),
         svg('<ellipse cx="120" cy="154" rx="84" ry="8" fill="#B8836B" fill-opacity="0.22"/>'
             '<path id="mitochondria-outer" d="M25 94 C26 48 64 28 118 28 C172 28 214 52 214 90 C214 132 174 152 120 152 C66 152 24 134 25 94 Z" fill="#E8854F" stroke="#9E481F" stroke-width="2.4"/>'
             '<path d="M35 88 C38 54 72 37 118 37 C164 37 198 54 202 82 C190 58 158 46 118 46 C74 46 44 62 35 88 Z" fill="#F7B88F" fill-opacity="0.62"/>'
             '<path id="mitochondria-inner" d="M37 93 C38 58 72 41 118 41 C166 41 202 60 202 90 C202 124 166 141 118 141 C72 141 36 125 37 93 Z" fill="#F5B487" stroke="#BA5D30" stroke-width="1.6"/>'
             # Realistic continuous invaginated cristae inner membrane folding into matrix
             '<path id="mitochondria-cristae" d="M46 92 C46 66 66 52 84 52 C88 52 90 56 88 72 C86 84 96 86 98 72 C100 54 106 49 116 49 C124 49 124 55 122 76 C120 88 131 89 133 76 C135 55 142 50 152 51 C162 52 162 59 158 77 C156 88 166 90 170 78 C174 62 184 62 190 74 C196 86 194 104 184 116 C174 128 162 126 164 108 C166 96 155 94 152 108 C149 128 140 132 130 132 C121 132 121 124 124 106 C126 95 115 94 113 106 C110 126 102 132 92 132 C82 132 82 124 85 108 C87 97 76 96 73 108 C70 124 58 124 52 114 C48 107 46 100 46 92 Z" fill="#FCE0C8" stroke="#B6562B" stroke-width="2" stroke-linejoin="round"/>'
             # Matrix granules & circular mtDNA
             '<circle cx="64" cy="84" r="5" fill="none" stroke="#C8633B" stroke-width="1.5"/>'
             '<circle cx="176" cy="96" r="4.5" fill="none" stroke="#C8633B" stroke-width="1.5"/>'
             '<circle cx="104" cy="90" r="2.2" fill="#C46A3E"/><circle cx="141" cy="92" r="2.2" fill="#C46A3E"/><circle cx="120" cy="92" r="2.0" fill="#C46A3E"/>'
             '<path d="M56 38 Q92 31 132 33" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" opacity="0.6"/>', "mit")),

        (entry("dna-double-helix", "DNA双螺旋", "DNA double helix", ["DNA", "double helix", "脱氧核糖核酸"], "biology",
               ["dna-strand-a", "dna-strand-b", "dna-base-pairs"], {"left": [22, 90], "right": [218, 90]}, ["strand_color_a", "strand_color_b", "base_pair_color", "uniform_scale", "rotation"], ["side"]),
         svg('<g id="dna-base-pairs">' + ''.join(
             f'<line x1="{x}" y1="{y1}" x2="{x}" y2="90" stroke="{c1}" stroke-width="3.2" stroke-linecap="round"/>'
             f'<line x1="{x}" y1="90" x2="{x}" y2="{y2}" stroke="{c2}" stroke-width="3.2" stroke-linecap="round"/>'
             for x, y1, y2, c1, c2 in [
                 (36,42,138,"#49A99A","#E8B34C"),(49,54,126,"#E0788F","#5A94C8"),(61,72,108,"#E8B34C","#49A99A"),
                 (85,112,68,"#5A94C8","#E0788F"),(97,130,50,"#49A99A","#E8B34C"),(110,140,40,"#E0788F","#5A94C8"),
                 (123,132,48,"#E8B34C","#49A99A"),(135,114,66,"#5A94C8","#E0788F"),(159,68,112,"#49A99A","#E8B34C"),
                 (171,50,130,"#E0788F","#5A94C8"),(184,40,140,"#E8B34C","#49A99A"),(197,50,130,"#5A94C8","#E0788F"),
             ]
         ) + '</g>'
             '<path id="dna-strand-b" d="M24 142 C52 142 62 38 110 38 C158 38 164 142 184 142 C202 142 210 118 218 90" fill="none" stroke="#C95E8E" stroke-width="7.5" stroke-linecap="round"/>'
             '<path d="M24 140 C52 140 62 36 110 36 C158 36 164 140 184 140 C202 140 210 116 218 88" fill="none" stroke="#F4B2CF" stroke-width="2" stroke-linecap="round" opacity="0.72"/>'
             '<path id="dna-strand-a" d="M24 38 C52 38 62 142 110 142 C158 142 164 38 184 38 C202 38 210 62 218 90" fill="none" stroke="#3675B5" stroke-width="7.5" stroke-linecap="round"/>'
             '<path d="M24 36 C52 36 62 140 110 140 C158 140 164 36 184 36 C202 36 210 60 218 88" fill="none" stroke="#9AC7F2" stroke-width="2" stroke-linecap="round" opacity="0.72"/>', "dna")),

        (entry("rna-strand", "RNA链", "RNA strand", ["RNA", "single stranded RNA", "核糖核酸"], "biology",
               ["rna-backbone", "rna-bases"], {"left": [20, 96], "right": [220, 86]}, ["strand_color", "base_colors", "uniform_scale", "rotation"], ["side"]),
         svg('<g id="rna-bases">' + ''.join(
             f'<line id="rna-base-{i+1}" x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="#57416B" stroke-width="2.4" stroke-linecap="round"/>'
             f'<rect id="rna-base-dot-{i+1}" x="{x-6}" y="{y1-6}" width="12" height="12" rx="4" fill="{col}" stroke="#4A385C" stroke-width="1.3"/>'
             f'<circle cx="{x-2}" cy="{y1-2}" r="1.8" fill="#FFFFFF" opacity="0.65"/>'
             for i, (x, y0, y1, col) in enumerate([
                 (42,84,50,"#E26E88"),(66,102,134,"#4BA8BE"),(90,82,48,"#E3B042"),
                 (114,104,136,"#57AE78"),(138,82,48,"#E26E88"),(162,102,134,"#4BA8BE"),(186,84,50,"#E3B042")
             ])
         ) + '</g>'
             '<path id="rna-backbone" d="M20 98 C34 72 52 72 66 98 C80 124 98 124 114 98 C130 72 148 72 162 98 C176 124 196 116 218 84" fill="none" stroke="#7B56A3" stroke-width="6.5" stroke-linecap="round"/>'
             '<path d="M20 96 C34 70 52 70 66 96 C80 122 98 122 114 96 C130 70 148 70 162 96 C176 122 196 114 218 82" fill="none" stroke="#C5A8E3" stroke-width="1.8" stroke-linecap="round" opacity="0.72"/>', "rna")),

        (entry("protein-enzyme", "蛋白质/酶", "Protein enzyme", ["enzyme", "globular protein", "蛋白质"], "biology",
               ["protein-surface", "protein-active-site", "protein-ribbon"], {"center": [120, 91], "active_site": [174, 77]}, common),
         svg('<ellipse cx="120" cy="158" rx="68" ry="7" fill="#8EA6B8" fill-opacity="0.24"/>'
             '<path id="protein-surface" d="M44 98 C28 70 46 38 78 34 C96 20 130 18 148 36 C178 32 196 52 196 74 C178 72 162 76 158 88 C162 100 180 102 196 98 C202 128 176 150 144 148 C126 162 90 160 72 142 C42 138 36 118 44 98 Z" fill="#89B4D4" stroke="#3F6B8C" stroke-width="2.2" stroke-linejoin="round"/>'
             '<path d="M52 94 C42 70 56 46 82 42 C98 30 126 28 142 42 C124 44 96 52 78 76 C66 92 60 112 66 130 C48 124 46 108 52 94 Z" fill="#C4E0F4" fill-opacity="0.62"/>'
             '<path id="protein-active-site" d="M162 74 C176 70 192 70 202 78 C206 86 204 94 196 98 C184 102 168 100 160 92 C156 84 156 78 162 74 Z" fill="#EF945E" stroke="#AA5126" stroke-width="1.8"/>'
             '<ellipse cx="179" cy="83" rx="11" ry="4" fill="#FCD1B3" fill-opacity="0.7"/>'
             '<path id="protein-ribbon" d="M64 88 C74 58 98 62 106 84 C114 106 134 100 142 66 M66 114 C86 134 112 128 124 106 C134 90 146 108 158 122" fill="none" stroke="#4D7AA1" stroke-width="5.5" stroke-linecap="round"/>'
             '<path d="M64 86 C74 56 98 60 106 82 C114 104 134 98 142 64" fill="none" stroke="#B6D6EE" stroke-width="1.8" stroke-linecap="round" opacity="0.72"/>'
             '<g id="protein-domains"><circle id="protein-domain-1" cx="82" cy="66" r="9.5" fill="#B5D4EA" stroke="#517EA3" stroke-width="1.4"/><circle id="protein-domain-2" cx="136" cy="126" r="10.5" fill="#B5D4EA" stroke="#517EA3" stroke-width="1.4"/></g>', "pro")),

        (entry("antibody", "抗体", "Antibody", ["immunoglobulin", "IgG", "抗体"], "biology",
               ["antibody-heavy-chains", "antibody-light-chains", "antibody-binding-sites"], {"left_site": [56, 26], "right_site": [184, 26], "fc": [120, 166]}, ["heavy_chain_color", "light_chain_color", "uniform_scale", "rotation"]),
         svg('<g id="antibody-heavy-chains">'
             # Left heavy chain (CH3, CH2, CH1, VH segmented domains)
             '<rect x="106" y="132" width="11.5" height="32" rx="5.5" fill="#7D58A3" stroke="#4F326E" stroke-width="1.6"/>'
             '<rect x="106" y="98" width="11.5" height="31" rx="5.5" fill="#8C67B2" stroke="#4F326E" stroke-width="1.6"/>'
             '<rect x="85" y="61" width="11.5" height="33" rx="5.5" fill="#8C67B2" stroke="#4F326E" stroke-width="1.6" transform="rotate(-38 91 78)"/>'
             '<rect x="62" y="32" width="11.5" height="32" rx="5.5" fill="#A682CA" stroke="#4F326E" stroke-width="1.6" transform="rotate(-38 68 48)"/>'
             # Right heavy chain
             '<rect x="122.5" y="132" width="11.5" height="32" rx="5.5" fill="#7D58A3" stroke="#4F326E" stroke-width="1.6"/>'
             '<rect x="122.5" y="98" width="11.5" height="31" rx="5.5" fill="#8C67B2" stroke="#4F326E" stroke-width="1.6"/>'
             '<rect x="143.5" y="61" width="11.5" height="33" rx="5.5" fill="#8C67B2" stroke="#4F326E" stroke-width="1.6" transform="rotate(38 149 78)"/>'
             '<rect x="166.5" y="32" width="11.5" height="32" rx="5.5" fill="#A682CA" stroke="#4F326E" stroke-width="1.6" transform="rotate(38 172 48)"/>'
             # Subtle specular highlights on Fc
             '<line x1="109.2" y1="103" x2="109.2" y2="158" stroke="#CBB0E5" stroke-width="1.8" stroke-linecap="round" opacity="0.65"/>'
             '<line x1="125.7" y1="103" x2="125.7" y2="158" stroke="#CBB0E5" stroke-width="1.8" stroke-linecap="round" opacity="0.65"/>'
             '</g>'
             '<g id="antibody-light-chains">'
             '<rect x="69" y="71" width="10" height="31" rx="4.8" fill="#CF6D9A" stroke="#8C3B61" stroke-width="1.5" transform="rotate(-38 74 86)"/>'
             '<rect x="47" y="43" width="10" height="30" rx="4.8" fill="#E390B6" stroke="#8C3B61" stroke-width="1.5" transform="rotate(-38 52 58)"/>'
             '<rect x="161" y="71" width="10" height="31" rx="4.8" fill="#CF6D9A" stroke="#8C3B61" stroke-width="1.5" transform="rotate(38 166 86)"/>'
             '<rect x="183" y="43" width="10" height="30" rx="4.8" fill="#E390B6" stroke="#8C3B61" stroke-width="1.5" transform="rotate(38 188 58)"/>'
             '</g>'
             # Disulfide bonds at hinge & Fab
             '<path id="antibody-hinge" d="M117.5 103 H122.5 M117.5 109 H122.5 M84 85 L91 79 M156 85 L149 79" fill="none" stroke="#E0A538" stroke-width="2.4" stroke-linecap="round"/>'
             '<g id="antibody-binding-sites">'
             '<path id="antibody-site-left" d="M40 36 C44 26 56 22 66 26 L58 38 C53 35 46 37 44 42 Z" fill="#F2B950" stroke="#A6741E" stroke-width="1.4" stroke-linejoin="round"/>'
             '<path id="antibody-site-right" d="M200 36 C196 26 184 22 174 26 L182 38 C187 35 194 37 196 42 Z" fill="#F2B950" stroke="#A6741E" stroke-width="1.4" stroke-linejoin="round"/>'
             '</g>', "ab")),

        (entry("enveloped-virus", "包膜病毒", "Enveloped virus", ["virus", "virion", "包膜病毒"], "biology",
               ["virus-envelope", "virus-spikes", "virus-capsid", "virus-genome"], {"center": [120, 90], "surface": [198, 90]}, common),
         svg('<g id="virus-spikes">' + ''.join(
             f'<line id="virus-spike-line-{i}" x1="120" y1="30" x2="120" y2="14" stroke="#9E3B4C" stroke-width="3.2" stroke-linecap="round" transform="rotate({i*24} 120 90)"/>'
             f'<ellipse id="virus-spike-head-{i}" cx="120" cy="11.5" rx="5.5" ry="3.8" fill="#E37184" stroke="#8F3042" stroke-width="1.3" transform="rotate({i*24} 120 90)"/>'
             for i in range(15)
         ) + '</g>'
             '<circle id="virus-envelope" cx="120" cy="90" r="60" fill="#8FB9D6" stroke="#3F6E8E" stroke-width="2.4"/>'
             '<circle cx="120" cy="90" r="53" fill="#BDD8EB" stroke="#6E9BBC" stroke-width="1.4"/>'
             '<path d="M84 54 A50 50 0 0 1 148 48" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity="0.65"/>'
             '<polygon id="virus-capsid" points="120,52 153,71 153,109 120,128 87,109 87,71" fill="#C99ED0" stroke="#7A4F82" stroke-width="2" stroke-linejoin="round"/>'
             '<polygon points="120,68 140,102 100,102" fill="#DCBCE1" stroke="#8F6396" stroke-width="1.2" opacity="0.8"/>'
             '<path d="M120 52 L120 68 M153 71 L140 102 M87 71 L100 102 M120 128 L100 102 M120 128 L140 102" fill="none" stroke="#9B6FA3" stroke-width="1.1" opacity="0.65"/>'
             '<path id="virus-genome" d="M99 88 C106 72 116 74 120 90 C124 106 134 106 141 90 M103 98 C110 112 122 108 128 92 C132 80 138 82 142 92" fill="none" stroke="#694182" stroke-width="2.8" stroke-linecap="round"/>', "vir")),

        (entry("lipid-bilayer", "脂质双层", "Lipid bilayer", ["cell membrane", "phospholipid bilayer", "脂质双层"], "biology",
               ["bilayer-upper-heads", "bilayer-lower-heads", "bilayer-tails"], {"left": [18, 90], "right": [222, 90]}, ["head_color", "tail_color", "uniform_scale", "rotation"], ["side"]),
         svg('<rect x="16" y="54" width="208" height="72" rx="6" fill="#FCEFD4" fill-opacity="0.48"/>'
             '<path id="bilayer-tails" d="' + ' '.join(
                 f'M{x-2} 61 Q{x-5} 74 {x-2} 87 M{x+2} 61 Q{x+6} 74 {x+3} 87 M{x-2} 119 Q{x-5} 106 {x-2} 93 M{x+2} 119 Q{x+6} 106 {x+3} 93'
                 for x in [24 + i * 19 for i in range(11)]
             ) + '" fill="none" stroke="#D98B42" stroke-width="2.2" stroke-linecap="round"/>'
             # Embedded transmembrane channel protein for biological realism
             '<path d="M108 42 C108 38 115 38 115 44 V136 C115 142 108 142 108 138 Z M125 42 C125 38 132 38 132 44 V136 C132 142 125 142 125 138 Z" fill="#8C67B2" stroke="#533673" stroke-width="1.5"/>'
             '<g id="bilayer-upper-heads">' + ''.join(
                 f'<circle id="bilayer-upper-{i}" cx="{24+i*19}" cy="54" r="7.5" fill="#4BA9C7" stroke="#286E85" stroke-width="1.4"/>'
                 f'<circle cx="{21.8+i*19}" cy="51.8" r="2.2" fill="#B5E8F7" opacity="0.78"/>'
                 for i in range(11)
             ) + '</g>'
             '<g id="bilayer-lower-heads">' + ''.join(
                 f'<circle id="bilayer-lower-{i}" cx="{24+i*19}" cy="126" r="7.5" fill="#4BA9C7" stroke="#286E85" stroke-width="1.4"/>'
                 f'<circle cx="{21.8+i*19}" cy="123.8" r="2.2" fill="#B5E8F7" opacity="0.78"/>'
                 for i in range(11)
             ) + '</g>', "bil")),
    ]
