"""High-detail generic laboratory instrument vectors authored for SVS."""


def assets(entry, svg):
    common = ["body_color", "accent_color", "display_color", "uniform_scale"]
    return [
        (entry("biosafety-cabinet", "生物安全柜", "Biosafety cabinet", ["BSC", "laminar flow cabinet", "生物安全柜"], "instruments",
               ["bsc-body", "bsc-sash", "bsc-worktop", "bsc-grille"], {"top": [120, 10], "bottom": [120, 169], "workspace": [120, 100]}, common, ["front"]),
         svg('<ellipse cx="120" cy="170" rx="84" ry="5.5" fill="#8EA6B0" fill-opacity="0.28"/>'
             '<rect id="bsc-body" x="38" y="12" width="164" height="156" rx="5" fill="#E8EFF2" stroke="#36515C" stroke-width="2"/>'
             '<rect x="42" y="16" width="18" height="148" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<rect x="182" y="16" width="16" height="148" fill="#C2D2D8" fill-opacity="0.45"/>'
             '<rect id="bsc-header" x="44" y="18" width="152" height="28" rx="3.5" fill="#468699" stroke="#2B5B69" stroke-width="1.6"/>'
             '<rect x="54" y="23" width="54" height="16" rx="2.5" fill="#1A323B" stroke="#102128" stroke-width="1.3"/>'
             '<path d="M60 31 H84 M92 31 H102" fill="none" stroke="#64DFC4" stroke-width="1.8" stroke-linecap="round"/>'
             '<circle id="bsc-indicator" cx="178" cy="31" r="5.5" fill="#45B594" stroke="#226E58" stroke-width="1.4"/>'
             '<circle cx="160" cy="31" r="4.5" fill="#E3EDF0" stroke="#2D5A68" stroke-width="1.2"/>'
             '<rect x="52" y="51" width="136" height="78" fill="#C9DDE3" stroke="#547480" stroke-width="1.4"/>'
             '<rect x="64" y="57" width="112" height="54" fill="#EDF6F8" stroke="#85A5B0" stroke-width="1"/>'
             '<rect id="bsc-sash" x="52" y="51" width="136" height="62" fill="#DDF3F8" fill-opacity="0.48" stroke="#3F7E91" stroke-width="2"/>'
             '<line x1="52" y1="113" x2="188" y2="113" stroke="#36515C" stroke-width="3"/>'
             '<path d="M62 58 L92 58 L62 92 Z" fill="#FFFFFF" fill-opacity="0.42"/>'
             '<path id="bsc-worktop" d="M46 128 H194 L186 144 H54 Z" fill="#A6BDC4" stroke="#46606B" stroke-width="1.8" stroke-linejoin="round"/>'
             '<path id="bsc-grille" d="M58 134 H182 M62 139 H178" fill="none" stroke="#4D6770" stroke-width="1.8" stroke-dasharray="6 4"/>'
             '<rect id="bsc-base" x="50" y="144" width="140" height="24" fill="#CFDCE0" stroke="#46606B" stroke-width="1.8"/>'
             '<rect x="56" y="148" width="16" height="20" fill="#47626E"/><rect x="168" y="148" width="16" height="20" fill="#47626E"/>', "bsc")),

        (entry("co2-incubator", "二氧化碳培养箱", "CO2 incubator", ["cell incubator", "CO2 incubator", "培养箱"], "instruments",
               ["incubator-body", "incubator-door", "incubator-shelves", "incubator-display"], {"top": [120, 12], "bottom": [120, 168], "door": [120, 101]}, common, ["front"]),
         svg('<ellipse cx="120" cy="169" rx="70" ry="5.5" fill="#8EA6B0" fill-opacity="0.28"/>'
             '<rect id="incubator-body" x="52" y="12" width="136" height="156" rx="7" fill="#E8EFF2" stroke="#36515C" stroke-width="2"/>'
             '<rect x="56" y="16" width="16" height="148" rx="3" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<rect x="170" y="16" width="14" height="148" rx="3" fill="#C4D4DA" fill-opacity="0.46"/>'
             '<rect x="60" y="17" width="120" height="24" rx="3.5" fill="#468699" stroke="#2B5B69" stroke-width="1.4"/>'
             '<rect id="incubator-display" x="67" y="21" width="56" height="16" rx="2.5" fill="#1A323B" stroke="#102128" stroke-width="1.3"/>'
             '<path d="M73 29 H96 M104 29 H117" fill="none" stroke="#64DFC4" stroke-width="1.8" stroke-linecap="round"/>'
             '<g id="incubator-controls"><circle id="incubator-control-1" cx="144" cy="29" r="5" fill="#45B594" stroke="#226E58" stroke-width="1.2"/><circle id="incubator-control-2" cx="163" cy="29" r="5" fill="#E27366" stroke="#9B3E35" stroke-width="1.2"/></g>'
             '<rect id="incubator-door" x="62" y="46" width="116" height="112" rx="4.5" fill="#D5E3E8" stroke="#4D6873" stroke-width="1.8"/>'
             '<rect id="incubator-window" x="72" y="56" width="92" height="90" rx="3" fill="#B5D4DE" fill-opacity="0.65" stroke="#537E8C" stroke-width="1.6"/>'
             '<path id="incubator-shelves" d="M76 80 H160 M76 105 H160 M76 130 H160" fill="none" stroke="#5C7C87" stroke-width="2.4"/>'
             '<rect x="84" y="72" width="18" height="7" rx="1.5" fill="#EB8F9A" stroke="#B35562" stroke-width="1"/>'
             '<rect x="114" y="72" width="18" height="7" rx="1.5" fill="#EB8F9A" stroke="#B35562" stroke-width="1"/>'
             '<rect x="92" y="97" width="22" height="7" rx="1.5" fill="#77C9B0" stroke="#3B8C75" stroke-width="1"/>'
             '<rect x="128" y="122" width="20" height="7" rx="1.5" fill="#F0BC65" stroke="#B37D28" stroke-width="1"/>'
             '<rect x="167" y="78" width="6" height="44" rx="2.5" fill="#4B6672" stroke="#2B3E47" stroke-width="1.1"/>'
             '<path d="M76 60 L102 60 L76 90 Z" fill="#FFFFFF" fill-opacity="0.4"/>', "inc")),

        (entry("autoclave", "高压灭菌器", "Autoclave", ["steam sterilizer", "autoclave", "高压灭菌锅"], "instruments",
               ["autoclave-body", "autoclave-door", "autoclave-lock", "autoclave-display"], {"top": [120, 10], "bottom": [120, 169], "door": [112, 98]}, common, ["front"]),
         svg('<ellipse cx="120" cy="170" rx="80" ry="5.5" fill="#8EA6B0" fill-opacity="0.28"/>'
             '<rect id="autoclave-body" x="42" y="10" width="156" height="159" rx="10" fill="#E8EFF2" stroke="#36515C" stroke-width="2"/>'
             '<rect x="46" y="14" width="18" height="151" rx="4" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<rect x="178" y="14" width="16" height="151" rx="4" fill="#C4D4DA" fill-opacity="0.44"/>'
             '<rect x="52" y="17" width="136" height="24" rx="4" fill="#468699" stroke="#2B5B69" stroke-width="1.4"/>'
             '<rect id="autoclave-display" x="59" y="21" width="54" height="16" rx="2.5" fill="#1A323B" stroke="#102128" stroke-width="1.3"/>'
             '<path d="M65 29 H88 M96 29 H107" fill="none" stroke="#F7C75E" stroke-width="1.8" stroke-linecap="round"/>'
             '<g id="autoclave-controls"><circle id="autoclave-control-1" cx="136" cy="29" r="5.2" fill="#45B594" stroke="#226E58" stroke-width="1.2"/><circle id="autoclave-control-2" cx="155" cy="29" r="5.2" fill="#E27366" stroke="#9B3E35" stroke-width="1.2"/><circle cx="173" cy="29" r="5.5" fill="#EDF4F7" stroke="#2E4A54" stroke-width="1.3"/><line x1="173" y1="29" x2="176" y2="26" stroke="#D14B55" stroke-width="1.3"/></g>'
             '<circle id="autoclave-door" cx="110" cy="102" r="52" fill="#8EA6B0" stroke="#344E59" stroke-width="2.2"/>'
             '<circle cx="110" cy="102" r="44" fill="#B8CCD4" stroke="#4D6873" stroke-width="1.6"/>'
             '<circle id="autoclave-chamber" cx="110" cy="102" r="35" fill="#D9E6EA" stroke="#5E7984" stroke-width="1.6"/>'
             '<path d="M84 82 A32 32 0 0 1 128 74" fill="none" stroke="#FFFFFF" stroke-width="3.4" stroke-linecap="round" opacity="0.65"/>'
             '<circle cx="110" cy="102" r="10" fill="#5D7884" stroke="#324B56" stroke-width="1.5"/>'
             '<path d="M110 74 V130 M82 102 H138" fill="none" stroke="#6E8994" stroke-width="3.2" stroke-linecap="round" opacity="0.7"/>'
             '<path id="autoclave-lock" d="M148 86 H180 V118 H148" fill="none" stroke="#344E59" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M150 86 H178 V116" fill="none" stroke="#7A95A1" stroke-width="2" stroke-linecap="round" opacity="0.6"/>', "aut")),

        (entry("spectrophotometer", "分光光度计", "Spectrophotometer", ["spectrometer", "UV Vis", "分光光度计"], "instruments",
               ["spectro-body", "spectro-lid", "spectro-cuvette-slot", "spectro-display", "spectro-controls"], {"top": [120, 26], "bottom": [120, 158], "sample": [92, 62]}, common, ["perspective"]),
         svg('<ellipse cx="120" cy="159" rx="76" ry="6" fill="#8EA6B0" fill-opacity="0.28"/>'
             '<path id="spectro-body" d="M38 78 L58 44 H182 L202 78 L190 156 H50 Z" fill="#E8EFF2" stroke="#36515C" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M42 78 L54 153 H72 L64 47 H59 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<path d="M168 47 H180 L198 78 L187 153 H168 Z" fill="#C4D4DA" fill-opacity="0.44"/>'
             '<path id="spectro-compartment" d="M54 62 L70 42 H130 L142 62 L128 84 H66 Z" fill="#526D78" stroke="#2D454F" stroke-width="1.8" stroke-linejoin="round"/>'
             '<rect id="spectro-cuvette-slot" x="87" y="45" width="22" height="33" rx="2.5" fill="#B5E5F0" fill-opacity="0.86" stroke="#337C91" stroke-width="1.6"/>'
             '<rect x="90" y="59" width="16" height="16" fill="#46B0D4" fill-opacity="0.78"/>'
             '<path id="spectro-lid" d="M46 48 L63 18 H126 L140 46 L128 54 H55 Z" fill="#4E8D9E" stroke="#2B5866" stroke-width="1.9" stroke-linejoin="round"/>'
             '<path d="M56 44 L68 23 H122 L132 42" fill="none" stroke="#9AD0DE" stroke-width="2" opacity="0.6"/>'
             '<path id="spectro-panel" d="M98 88 H186 L180 144 H94 Z" fill="#CFDDE2" stroke="#536F7A" stroke-width="1.6" stroke-linejoin="round"/>'
             '<rect id="spectro-display" x="106" y="96" width="66" height="26" rx="3" fill="#1A323B" stroke="#102128" stroke-width="1.5"/>'
             '<path d="M111 116 Q122 115 129 103 Q136 116 146 110 Q155 117 167 116" fill="none" stroke="#64DFC4" stroke-width="1.8" stroke-linecap="round"/>'
             '<g id="spectro-controls">'
             '<circle id="spectro-control-1" cx="110" cy="133" r="4.8" fill="#45B594" stroke="#226E58" stroke-width="1.2"/>'
             '<circle id="spectro-control-2" cx="128" cy="133" r="4.8" fill="#E8F1F4" stroke="#536E78" stroke-width="1.2"/>'
             '<circle id="spectro-control-3" cx="146" cy="133" r="4.8" fill="#E8F1F4" stroke="#536E78" stroke-width="1.2"/>'
             '<circle id="spectro-control-4" cx="164" cy="133" r="4.8" fill="#E27366" stroke="#9B3E35" stroke-width="1.2"/>'
             '</g>', "spc")),

        (entry("microplate-reader", "酶标仪", "Microplate reader", ["plate reader", "ELISA reader", "酶标仪"], "instruments",
               ["reader-body", "reader-tray", "reader-display", "reader-controls"], {"top": [120, 26], "bottom": [120, 160], "tray": [120, 99]}, common, ["front"]),
         svg('<ellipse cx="120" cy="161" rx="82" ry="6" fill="#8EA6B0" fill-opacity="0.28"/>'
             '<path id="reader-body" d="M40 54 Q40 36 58 32 H182 Q200 36 200 54 V150 Q200 159 188 159 H52 Q40 159 40 150 Z" fill="#E8EFF2" stroke="#36515C" stroke-width="2"/>'
             '<path d="M44 54 Q44 40 58 36 H76 L72 155 H52 Q44 155 44 148 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<path id="reader-top" d="M54 48 L70 24 H170 L186 48 Z" fill="#4E8D9E" stroke="#2B5866" stroke-width="1.9" stroke-linejoin="round"/>'
             '<line x1="72" y1="29" x2="168" y2="29" stroke="#9CD0DE" stroke-width="2" opacity="0.65"/>'
             '<rect x="54" y="74" width="132" height="52" rx="4" fill="#48636E" stroke="#2B3E47" stroke-width="1.5"/>'
             '<rect id="reader-tray" x="62" y="80" width="116" height="42" rx="4" fill="#DCE9EE" stroke="#4D6A75" stroke-width="1.7"/>'
             '<path id="reader-tray-grid" d="M74 92 H166 M74 104 H166 M88 85 V116 M106 85 V116 M124 85 V116 M142 85 V116 M160 85 V116" fill="none" stroke="#6E94A1" stroke-width="1.4"/>'
             '<rect id="reader-display" x="62" y="133" width="64" height="19" rx="3" fill="#1A323B" stroke="#102128" stroke-width="1.4"/>'
             '<path d="M68 143 H94 M102 143 H118" fill="none" stroke="#64DFC4" stroke-width="1.8" stroke-linecap="round"/>'
             '<g id="reader-controls"><circle id="reader-start" cx="147" cy="142" r="6.8" fill="#45B594" stroke="#226E58" stroke-width="1.4"/><circle id="reader-stop" cx="169" cy="142" r="6.8" fill="#E27366" stroke="#9B3E35" stroke-width="1.4"/></g>', "mpr")),

        (entry("gel-electrophoresis-unit", "凝胶电泳槽", "Gel electrophoresis unit", ["gel box", "electrophoresis tank", "电泳槽"], "instruments",
               ["gel-tank", "gel-lid", "gel-tray", "gel-wells", "gel-electrodes"], {"left": [30, 90], "right": [210, 90], "sample": [120, 86]}, common, ["perspective"]),
         svg('<ellipse cx="120" cy="150" rx="82" ry="7" fill="#8EA6B0" fill-opacity="0.26"/>'
             '<path id="gel-tank" d="M30 62 L54 38 H194 L210 58 L188 146 H48 Z" fill="#DDF3F8" fill-opacity="0.62" stroke="#3D788C" stroke-width="2.1" stroke-linejoin="round"/>'
             '<path id="gel-buffer" d="M40 84 L60 60 H188 L199 76 L182 138 H54 Z" fill="#6AC3DF" fill-opacity="0.45" stroke="#3A8CA6" stroke-width="1.4"/>'
             '<path id="gel-tray" d="M64 70 H176 L167 128 H74 Z" fill="#EFE0AE" fill-opacity="0.88" stroke="#A8893E" stroke-width="1.6" stroke-linejoin="round"/>'
             '<path id="gel-wells" d="M81 76 H95 V86 H81 Z M101 76 H115 V86 H101 Z M121 76 H135 V86 H121 Z M141 76 H155 V86 H141 Z" fill="#5D4D37"/>'
             # Visible DNA bands migrating in lanes
             '<path d="M83 96 H93 M83 108 H93 M83 118 H93 M103 99 H113 M103 114 H113 M123 94 H133 M123 106 H133 M143 102 H153 M143 116 H153" fill="none" stroke="#4D78B8" stroke-width="2.8" stroke-linecap="round" opacity="0.8"/>'
             '<g id="gel-electrodes">'
             '<line id="gel-electrode-positive" x1="42" y1="68" x2="64" y2="68" stroke="#D14852" stroke-width="4.5" stroke-linecap="round"/>'
             '<circle cx="42" cy="68" r="4.5" fill="#D14852" stroke="#8C262E" stroke-width="1.2"/>'
             '<line id="gel-electrode-negative" x1="184" y1="68" x2="204" y2="68" stroke="#2D434D" stroke-width="4.5" stroke-linecap="round"/>'
             '<circle cx="204" cy="68" r="4.5" fill="#2D434D" stroke="#16242B" stroke-width="1.2"/>'
             '</g>'
             '<path id="gel-lid" d="M42 52 L60 30 H198 L212 48" fill="none" stroke="#5A8391" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M68 42 H184" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity="0.7"/>', "gel")),

        (entry("electrophoresis-power-supply", "电泳电源", "Electrophoresis power supply", ["power supply", "electrophoresis supply", "电泳电源"], "instruments",
               ["power-body", "power-display", "power-controls", "power-terminals"], {"left": [38, 96], "right": [202, 96]}, common, ["front"]),
         svg('<ellipse cx="120" cy="158" rx="80" ry="6" fill="#8EA6B0" fill-opacity="0.28"/>'
             '<path id="power-handle" d="M78 44 V26 Q78 22 84 22 H156 Q162 22 162 26 V44" fill="none" stroke="#4B6672" stroke-width="6.5" stroke-linecap="round"/>'
             '<rect id="power-body" x="38" y="42" width="164" height="114" rx="9" fill="#E8EFF2" stroke="#36515C" stroke-width="2"/>'
             '<rect x="42" y="46" width="16" height="106" rx="4" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<rect x="48" y="52" width="144" height="50" rx="5" fill="#468699" stroke="#2B5B69" stroke-width="1.5"/>'
             '<rect id="power-display" x="58" y="60" width="84" height="34" rx="3.5" fill="#1A323B" stroke="#102128" stroke-width="1.5"/>'
             '<path d="M66 73 H98 M66 84 H86 M108 73 H132 M108 84 H126" fill="none" stroke="#64DFC4" stroke-width="2.2" stroke-linecap="round"/>'
             '<g id="power-controls">'
             '<circle id="power-control-1" cx="64" cy="126" r="6.5" fill="#DCE8EC" stroke="#4E6973" stroke-width="1.5"/>'
             '<circle id="power-control-2" cx="86" cy="126" r="6.5" fill="#DCE8EC" stroke="#4E6973" stroke-width="1.5"/>'
             '<circle id="power-control-3" cx="108" cy="126" r="7" fill="#45B594" stroke="#226E58" stroke-width="1.5"/>'
             '</g>'
             '<g id="power-terminals">'
             '<circle id="power-terminal-red" cx="156" cy="126" r="9.5" fill="#DF5C56" stroke="#94322E" stroke-width="2"/>'
             '<circle cx="156" cy="126" r="4" fill="#4D1A18"/>'
             '<circle id="power-terminal-black" cx="182" cy="126" r="9.5" fill="#324852" stroke="#1A2A31" stroke-width="2"/>'
             '<circle cx="182" cy="126" r="4" fill="#0F191E"/>'
             '</g>', "pwr")),

        (entry("blot-transfer-tank", "转膜槽", "Blot transfer tank", ["western blot transfer", "transfer tank", "转膜槽"], "instruments",
               ["transfer-tank", "transfer-lid", "transfer-cassette", "transfer-electrodes"], {"top": [120, 24], "bottom": [120, 158]}, common, ["front"]),
         svg('<ellipse cx="120" cy="160" rx="64" ry="5.5" fill="#8EA6B0" fill-opacity="0.28"/>'
             '<path id="transfer-tank" d="M52 55 H188 L178 158 H62 Z" fill="#DDF2F7" fill-opacity="0.62" stroke="#3D788C" stroke-width="2.1" stroke-linejoin="round"/>'
             '<path id="transfer-buffer" d="M58 90 Q120 96 182 90 L176 152 H64 Z" fill="#63BEDB" fill-opacity="0.46"/>'
             '<rect id="transfer-cassette" x="84" y="64" width="72" height="80" rx="4.5" fill="#2A4650" stroke="#192D34" stroke-width="1.8"/>'
             '<rect x="92" y="72" width="56" height="64" rx="2" fill="#DCE9ED" fill-opacity="0.22"/>'
             '<path id="transfer-cassette-grid" d="M96 72 V136 M108 72 V136 M120 72 V136 M132 72 V136 M144 72 V136 M90 84 H150 M90 98 H150 M90 112 H150 M90 126 H150" fill="none" stroke="#A6D4DE" stroke-width="1.5"/>'
             '<path id="transfer-lid" d="M46 57 L62 28 H178 L194 57 Z" fill="#7FB1BE" fill-opacity="0.78" stroke="#3B6D7A" stroke-width="2" stroke-linejoin="round"/>'
             '<g id="transfer-electrodes">'
             '<circle id="transfer-positive" cx="78" cy="42" r="6.8" fill="#DF5C56" stroke="#94322E" stroke-width="1.5"/>'
             '<circle id="transfer-negative" cx="162" cy="42" r="6.8" fill="#2D434D" stroke="#16242B" stroke-width="1.5"/>'
             '</g>'
             '<path d="M62 64 L68 148" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" opacity="0.72"/>', "blt")),

        (entry("orbital-shaker", "摇床", "Orbital shaker", ["lab shaker", "orbital shaker", "振荡器"], "instruments",
               ["shaker-body", "shaker-platform", "shaker-clamps", "shaker-display"], {"top": [120, 30], "bottom": [120, 159]}, common, ["perspective"]),
         svg('<ellipse cx="120" cy="160" rx="76" ry="6" fill="#8EA6B0" fill-opacity="0.28"/>'
             '<path id="shaker-body" d="M44 84 L62 62 H182 L198 84 L188 158 H54 Z" fill="#E8EFF2" stroke="#36515C" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M48 85 L58 155 H74 L68 66 Z" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<path id="shaker-platform" d="M40 64 L66 30 H186 L204 58 L182 88 H60 Z" fill="#5B95A6" stroke="#326170" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M49 62 L70 35 H182 L196 56 L178 82 H64 Z" fill="#8FC0CE" fill-opacity="0.78"/>'
             '<g id="shaker-clamps">'
             '<ellipse id="shaker-clamp-1" cx="84" cy="60" rx="13" ry="8" fill="#E2F2F5" fill-opacity="0.5" stroke="#2D4E59" stroke-width="2.4"/>'
             '<ellipse id="shaker-clamp-2" cx="124" cy="52" rx="13" ry="8" fill="#E2F2F5" fill-opacity="0.5" stroke="#2D4E59" stroke-width="2.4"/>'
             '<ellipse id="shaker-clamp-3" cx="164" cy="56" rx="13" ry="8" fill="#E2F2F5" fill-opacity="0.5" stroke="#2D4E59" stroke-width="2.4"/>'
             '</g>'
             '<rect x="58" y="106" width="126" height="38" rx="5" fill="#D0DFE4" stroke="#536E78" stroke-width="1.4"/>'
             '<rect id="shaker-display" x="67" y="114" width="60" height="22" rx="3" fill="#1A323B" stroke="#102128" stroke-width="1.4"/>'
             '<path d="M74 125 H96 M104 125 H119" fill="none" stroke="#64DFC4" stroke-width="1.8" stroke-linecap="round"/>'
             '<g id="shaker-controls"><circle id="shaker-control-1" cx="148" cy="125" r="7.2" fill="#45B594" stroke="#226E58" stroke-width="1.4"/><circle id="shaker-control-2" cx="170" cy="125" r="7.2" fill="#E27366" stroke="#9B3E35" stroke-width="1.4"/></g>', "shk")),

        (entry("water-bath", "恒温水浴锅", "Laboratory water bath", ["water bath", "heated bath", "水浴锅"], "instruments",
               ["bath-body", "bath-lid", "bath-water", "bath-rack", "bath-display"], {"top": [120, 26], "bottom": [120, 159], "sample": [120, 78]}, common, ["perspective"]),
         svg('<ellipse cx="120" cy="160" rx="78" ry="6" fill="#8EA6B0" fill-opacity="0.28"/>'
             '<path id="bath-lid" d="M60 53 L72 18 H180 L190 53 L176 60 H72 Z" fill="#CBE4EB" fill-opacity="0.68" stroke="#3D7585" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M76 24 H174" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity="0.72"/>'
             '<rect id="bath-hinge" x="98" y="50" width="44" height="11" rx="3.5" fill="#4A6672" stroke="#2A3E47" stroke-width="1.5"/>'
             '<path id="bath-body" d="M38 82 L56 60 H184 L202 82 L191 158 H49 Z" fill="#E8EFF2" stroke="#36515C" stroke-width="2" stroke-linejoin="round"/>'
             '<path id="bath-water" d="M56 78 L70 64 H172 L188 78 L174 100 H70 Z" fill="#4CB4D6" fill-opacity="0.68" stroke="#2D83A1" stroke-width="1.5" stroke-linejoin="round"/>'
             '<path id="bath-rack" d="M76 72 H174 M80 84 H180 M94 66 V94 M116 65 V96 M138 65 V96 M160 66 V94" fill="none" stroke="#3A6370" stroke-width="1.6"/>'
             '<rect x="58" y="112" width="126" height="36" rx="5" fill="#CFDDE2" stroke="#536E78" stroke-width="1.4"/>'
             '<rect id="bath-display" x="66" y="119" width="58" height="22" rx="3" fill="#1A323B" stroke="#102128" stroke-width="1.4"/>'
             '<path d="M73 130 H98 M106 130 H117" fill="none" stroke="#F7C75E" stroke-width="1.8" stroke-linecap="round"/>'
             '<g id="bath-controls"><circle id="bath-control-1" cx="148" cy="130" r="7" fill="#45B594" stroke="#226E58" stroke-width="1.4"/><circle id="bath-control-2" cx="170" cy="130" r="7" fill="#E27366" stroke="#9B3E35" stroke-width="1.4"/></g>', "bth")),

        (entry("laboratory-freezer", "实验室低温冰箱", "Laboratory freezer", ["ultra low freezer", "lab freezer", "低温冰箱"], "instruments",
               ["freezer-body", "freezer-door", "freezer-handle", "freezer-display"], {"top": [120, 9], "bottom": [120, 170], "door": [120, 101]}, common, ["front"]),
         svg('<ellipse cx="120" cy="171" rx="68" ry="5" fill="#8EA6B0" fill-opacity="0.28"/>'
             '<rect id="freezer-body" x="56" y="9" width="128" height="160" rx="6" fill="#E8EFF2" stroke="#36515C" stroke-width="2"/>'
             '<rect x="60" y="13" width="14" height="152" rx="3" fill="#FFFFFF" fill-opacity="0.48"/>'
             '<rect x="64" y="15" width="112" height="22" rx="3.5" fill="#3D7D91" stroke="#245566" stroke-width="1.4"/>'
             '<rect id="freezer-display" x="70" y="18" width="54" height="16" rx="2.5" fill="#1A323B" stroke="#102128" stroke-width="1.3"/>'
             '<path d="M76 26 H98 M105 26 H117" fill="none" stroke="#7AE0FF" stroke-width="1.8" stroke-linecap="round"/>'
             '<circle id="freezer-alarm" cx="152" cy="26" r="5.5" fill="#E27366" stroke="#9B3E35" stroke-width="1.3"/>'
             '<circle cx="168" cy="26" r="4" fill="#45B594" stroke="#226E58" stroke-width="1.1"/>'
             '<rect id="freezer-door" x="64" y="42" width="112" height="114" rx="4" fill="#D5E3E8" stroke="#4D6873" stroke-width="1.8"/>'
             '<rect id="freezer-seal" x="71" y="49" width="98" height="100" rx="2" fill="none" stroke="#89A3AC" stroke-width="1.4"/>'
             '<rect id="freezer-handle" x="152" y="72" width="11" height="52" rx="4.5" fill="#46616D" stroke="#263942" stroke-width="1.4"/>'
             '<line x1="155" y1="78" x2="155" y2="118" stroke="#9AB4C0" stroke-width="1.8" stroke-linecap="round" opacity="0.65"/>'
             '<path d="M74 162 H166" fill="none" stroke="#6E8894" stroke-width="3" stroke-dasharray="7 4"/>', "frz")),

        (entry("analytical-balance", "分析天平", "Analytical balance", ["laboratory balance", "precision scale", "分析天平"], "instruments",
               ["balance-base", "balance-draft-shield", "balance-pan", "balance-display", "balance-controls"], {"top": [120, 22], "bottom": [120, 160], "sample": [120, 92]}, common, ["front"]),
         svg('<ellipse cx="120" cy="161" rx="74" ry="5.5" fill="#8EA6B0" fill-opacity="0.28"/>'
             '<rect id="balance-draft-shield" x="62" y="24" width="116" height="86" rx="3" fill="#DDF3F8" fill-opacity="0.52" stroke="#3D788C" stroke-width="2"/>'
             '<path id="balance-shield-frame" d="M72 25 V109 M168 25 V109 M63 40 H177" fill="none" stroke="#5A8391" stroke-width="1.6"/>'
             '<path d="M74 44 L106 44 L74 86 Z" fill="#FFFFFF" fill-opacity="0.45"/>'
             '<rect x="115" y="92" width="10" height="16" fill="#7D96A1" stroke="#46606B" stroke-width="1.3"/>'
             '<ellipse id="balance-pan" cx="120" cy="90" rx="36" ry="9.5" fill="#B5CAD1" stroke="#46606B" stroke-width="1.8"/>'
             '<ellipse cx="120" cy="88.8" rx="28" ry="5.5" fill="#DCE9ED" stroke="#7A97A1" stroke-width="1"/>'
             '<path id="balance-base" d="M46 108 H194 L184 159 H56 Z" fill="#E8EFF2" stroke="#36515C" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M51 111 H189 L186 120 H54 Z" fill="#FFFFFF" fill-opacity="0.52"/>'
             '<rect id="balance-display" x="68" y="124" width="68" height="22" rx="3" fill="#1A323B" stroke="#102128" stroke-width="1.4"/>'
             '<path d="M75 135 H108 M116 135 H129" fill="none" stroke="#64DFC4" stroke-width="2" stroke-linecap="round"/>'
             '<g id="balance-controls"><circle id="balance-control-1" cx="154" cy="135" r="6.5" fill="#DCE8EC" stroke="#4D6873" stroke-width="1.4"/><circle id="balance-control-2" cx="174" cy="135" r="6.5" fill="#45B594" stroke="#226E58" stroke-width="1.4"/></g>', "bal")),
    ]
