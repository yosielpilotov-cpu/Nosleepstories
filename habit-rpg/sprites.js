// DIBUJOS: personajes, iconos y paisajes en SVG. La luz viene siempre de la izquierda.
globalThis.ART = (() => {
  const wrap = (body, label) => `<svg viewBox="0 0 200 200" role="img" aria-label="${label}">${body}</svg>`;
  const shadow = (rx) => `<ellipse cx="100" cy="190" rx="${rx}" ry="8" fill="#0b2a2b" opacity=".45"/>`;
  const people = {
    heroe: wrap(`${shadow(46)}
      <path d="M70 78Q44 130 52 188H148Q158 128 130 78Z" fill="#b8321f"/><path d="M118 78Q146 130 148 188H122Q130 130 108 78Z" fill="#80201b"/>
      <path d="M78 92H122L128 160H72Z" fill="#2f4f56"/><path d="M108 92H122L128 160H112Z" fill="#203a41"/>
      <path d="M72 138H128V148H72Z" fill="#8a5a34"/><rect x="93" y="136" width="14" height="14" rx="2" fill="#f0c25c"/>
      <path d="M78 158H96V188H74Z" fill="#4a3428"/><path d="M104 158H124L128 188H106Z" fill="#35251e"/>
      <circle cx="100" cy="62" r="27" fill="#e9b48c"/><path d="M108 36Q130 44 126 68Q122 86 104 89Q118 66 108 36Z" fill="#c98a66"/>
      <path d="M66 70Q58 24 100 20Q142 24 134 72Q128 44 100 42Q74 44 66 70Z" fill="#d8452b"/><path d="M104 20Q142 24 134 72Q128 46 104 42Z" fill="#9c2a1f"/>
      <circle cx="91" cy="64" r="3.6" fill="#1c2b2e"/><circle cx="110" cy="64" r="3.6" fill="#1c2b2e"/><path d="M94 76Q101 80 107 76" stroke="#7d4a36" stroke-width="3" fill="none" stroke-linecap="round"/>
      <path d="M120 96Q150 104 152 126" stroke="#2f4f56" stroke-width="15" fill="none" stroke-linecap="round"/><circle cx="153" cy="130" r="8" fill="#e9b48c"/>
      <path d="M148 134L172 52L180 46L180 56L158 138Z" fill="#dfeceb"/><path d="M180 46L180 56L158 138L154 136Z" fill="#9db8ba"/><path d="M142 124L168 132" stroke="#f0c25c" stroke-width="7" stroke-linecap="round"/>
      <path d="M80 98Q52 108 48 128" stroke="#3b626a" stroke-width="15" fill="none" stroke-linecap="round"/>
      <circle cx="46" cy="124" r="25" fill="#ffd98a" opacity=".3"/><path d="M46 100Q60 118 56 130Q52 142 44 141Q32 138 36 124Q40 122 42 126Q46 116 46 100Z" fill="#ff9a3d"/><path d="M46 120Q52 130 48 137Q42 139 41 132Q45 130 46 120Z" fill="#fff0b8"/>`, "Tu héroe con la brasa en la mano"),
    perezoso: wrap(`${shadow(66)}
      <path d="M30 188Q18 104 62 74Q100 48 142 74Q184 106 170 188Z" fill="#6f9a4e"/><path d="M120 62Q184 88 170 188H128Q152 120 120 62Z" fill="#48733f"/>
      <path d="M36 120Q50 108 62 122Q74 108 88 120" stroke="#a5c76b" stroke-width="7" fill="none" stroke-linecap="round"/>
      <ellipse cx="96" cy="98" rx="40" ry="34" fill="#e8d3ae"/><path d="M112 67Q138 78 136 100Q132 128 102 132Q124 104 112 67Z" fill="#c9ab7f"/>
      <path d="M62 92Q76 80 88 100Q76 112 62 104Z" fill="#6b4a35"/><path d="M130 92Q118 80 106 100Q118 112 130 104Z" fill="#6b4a35"/>
      <path d="M68 98Q76 103 84 98M110 98Q118 103 126 98" stroke="#fff3d6" stroke-width="4" fill="none" stroke-linecap="round"/>
      <ellipse cx="97" cy="108" rx="8" ry="6" fill="#3a2820"/><path d="M84 119Q97 127 110 119" stroke="#6b4a35" stroke-width="4" fill="none" stroke-linecap="round"/>
      <path d="M40 130Q20 158 44 178" stroke="#83ad5a" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M38 176l-6 14M47 180l-2 13M56 178l3 13" stroke="#f3ead2" stroke-width="6" stroke-linecap="round"/>
      <path d="M160 130Q180 158 156 178" stroke="#3f6839" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M146 178l-3 13M155 180l2 13M164 176l6 13" stroke="#d3c7a8" stroke-width="6" stroke-linecap="round"/>
      <path d="M76 62Q70 40 84 34Q90 48 84 62Z" fill="#a5c76b"/><circle cx="120" cy="56" r="9" fill="#e8604a"/><circle cx="117" cy="53" r="3" fill="#ffd0c0"/>`, "Perezoso de Musgo"),
    cuervo: wrap(`${shadow(44)}
      <path d="M126 96Q190 70 194 24Q160 40 146 34Q138 62 112 78Z" fill="#23304a"/><path d="M74 96Q10 74 4 28Q40 44 54 36Q62 64 90 78Z" fill="#3c4f74"/>
      <path d="M62 120Q60 60 104 56Q146 62 140 122Q136 164 100 176Q66 162 62 120Z" fill="#33446a"/><path d="M112 57Q146 66 140 122Q136 164 100 176Q128 124 112 57Z" fill="#1e2a45"/>
      <path d="M84 170L70 194L100 184L128 194L116 170Z" fill="#1e2a45"/><path d="M86 176V190M112 176V190" stroke="#e39a3c" stroke-width="5" stroke-linecap="round"/>
      <circle cx="100" cy="56" r="33" fill="#3c4f74"/><path d="M110 25Q136 34 132 60Q126 86 104 89Q122 58 110 25Z" fill="#243353"/>
      <path d="M86 26Q82 8 92 4Q94 16 100 24Q104 8 114 8Q110 20 108 28Z" fill="#3c4f74"/>
      <circle cx="86" cy="52" r="11" fill="#fff"/><circle cx="114" cy="52" r="11" fill="#e4e9ef"/><circle cx="90" cy="49" r="5" fill="#d8303f"/><circle cx="109" cy="56" r="5" fill="#d8303f"/>
      <path d="M88 66H112L100 88Z" fill="#f2ab45"/><path d="M100 66H112L100 88Z" fill="#c67a28"/>
      <path d="M76 116Q100 142 126 114" stroke="#f0c25c" stroke-width="4" fill="none"/><path d="M100 126l9 11-9 13-9-13z" fill="#7fe0d6"/><path d="M100 126l9 11-9 13z" fill="#3fa9a6"/><circle cx="82" cy="123" r="5" fill="#e8604a"/><circle cx="119" cy="122" r="5" fill="#f0c25c"/>`, "Cuervo Distractor"),
    espectro: wrap(`${shadow(40)}
      <path d="M44 170Q32 40 100 22Q168 40 156 170Q146 190 136 170Q126 154 114 176Q102 198 90 176Q78 154 66 174Q54 192 44 170Z" fill="#a8c4d8"/><path d="M112 25Q168 48 156 170Q146 190 136 170Q130 160 122 164Q148 90 112 25Z" fill="#6d8eae"/>
      <path d="M62 94Q60 50 100 46Q140 50 138 94Q132 128 100 130Q68 128 62 94Z" fill="#1c3047"/>
      <circle cx="82" cy="86" r="15" fill="#fff6d8"/><circle cx="118" cy="86" r="15" fill="#fff6d8"/><circle cx="82" cy="88" r="6" fill="#c22f3a"/><circle cx="118" cy="88" r="6" fill="#c22f3a"/>
      <path d="M68 106Q82 114 95 105M105 105Q118 114 132 106" stroke="#7f6c9c" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="100" cy="117" rx="7" ry="8" fill="#60809e"/>
      <path d="M50 122Q22 118 18 92" stroke="#a8c4d8" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M150 122Q178 118 182 92" stroke="#6d8eae" stroke-width="13" fill="none" stroke-linecap="round"/>
      <path d="M170 34A17 17 0 1 0 186 60A21 21 0 0 1 170 34Z" fill="#ffe9ac"/>`, "Espectro del Desvelo"),
    rey: wrap(`${shadow(84)}
      <path d="M22 190V34Q28 14 42 30L52 50H148L158 30Q172 14 178 34V190Z" fill="#4b3140"/><path d="M148 50L158 30Q172 14 178 34V190H146Z" fill="#33202e"/>
      <path d="M38 188Q38 96 72 88H128Q162 96 162 188Z" fill="#a92c3b"/><path d="M116 88H128Q162 96 162 188H126Q138 130 116 88Z" fill="#741b2e"/>
      <path d="M58 92Q100 122 142 92L136 112Q100 138 64 112Z" fill="#f4ead8"/><path d="M76 110l3 7M100 118v8M124 110l-3 7" stroke="#33202e" stroke-width="5" stroke-linecap="round"/>
      <circle cx="100" cy="70" r="29" fill="#c9b8a8"/><path d="M110 43Q132 52 128 74Q122 97 102 99Q120 70 110 43Z" fill="#9d8a80"/>
      <path d="M74 80Q78 146 100 156Q124 146 126 80Q100 98 74 80Z" fill="#ece6da"/><path d="M108 90L126 80Q124 146 100 156Q114 122 108 90Z" fill="#bfb6ac"/>
      <path d="M82 68H95M106 68H119" stroke="#33202e" stroke-width="5" stroke-linecap="round"/><path d="M80 58L96 62M121 58L105 62" stroke="#ece6da" stroke-width="5" stroke-linecap="round"/><ellipse cx="100" cy="90" rx="7" ry="5" fill="#33202e"/>
      <path d="M68 48L62 16L82 32L100 8L118 32L138 16L132 48Z" fill="#f0c25c"/><path d="M100 8L118 32L138 16L132 48H106Z" fill="#c08a33"/><circle cx="100" cy="38" r="5" fill="#e8604a"/>
      <path d="M46 130Q30 150 44 164" stroke="#c23a47" stroke-width="20" fill="none" stroke-linecap="round"/><circle cx="50" cy="160" r="10" fill="#c9b8a8"/>
      <path d="M150 128Q172 146 158 166" stroke="#741b2e" stroke-width="20" fill="none" stroke-linecap="round"/>
      <path d="M136 152H164M136 186H164" stroke="#f0c25c" stroke-width="6" stroke-linecap="round"/><path d="M140 155H160Q158 166 151 169Q158 173 160 183H140Q142 173 149 169Q142 166 140 155Z" fill="#d9efee"/><path d="M143 182Q150 172 157 182Z" fill="#e6b45a"/>`, "El Rey Después, dormido en su trono"),
    ermitana: wrap(`${shadow(52)}
      <path d="M50 188Q48 92 84 76H116Q152 92 150 188Z" fill="#3f7d78"/><path d="M108 76H116Q152 92 150 188H118Q132 126 108 76Z" fill="#275b5b"/>
      <path d="M62 78Q60 26 100 22Q140 26 138 78Q132 100 100 104Q68 100 62 78Z" fill="#5c9d94"/><path d="M112 24Q140 32 138 78Q132 100 104 104Q130 66 112 24Z" fill="#34706c"/>
      <circle cx="100" cy="70" r="24" fill="#b97b55"/><path d="M76 66Q82 42 100 46Q118 42 124 66Q112 54 100 56Q88 54 76 66Z" fill="#f1ede4"/>
      <path d="M85 71Q91 66 96 71M105 71Q111 66 116 71" stroke="#3a2820" stroke-width="3.5" fill="none" stroke-linecap="round"/><path d="M91 82Q100 89 109 82" stroke="#7a452f" stroke-width="3.5" fill="none" stroke-linecap="round"/>
      <path d="M160 188V60Q160 40 146 42" stroke="#7a5236" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="144" cy="58" r="20" fill="#ffd98a" opacity=".35"/><rect x="134" y="46" width="20" height="24" rx="5" fill="#ffb14e"/><path d="M144 51Q151 61 144 67Q137 61 144 51Z" fill="#fff0b8"/>
      <path d="M134 116Q150 116 158 122" stroke="#275b5b" stroke-width="15" fill="none" stroke-linecap="round"/><circle cx="160" cy="124" r="8" fill="#b97b55"/>`, "La ermitaña Alba"),
    cofre: wrap(`${shadow(70)}
      <path d="M50 92Q100 22 150 92Z" fill="#ffe3a0" opacity=".35"/><path d="M34 74Q38 40 66 40H134Q162 40 166 74V88H34Z" fill="#8d5a35"/><path d="M134 40Q162 40 166 74V88H142Q144 58 134 40Z" fill="#603a26"/>
      <path d="M34 88H166L160 104H40Z" fill="#ffd98a"/><path d="M34 104H166V184H34Z" fill="#a66b3d"/><path d="M140 104H166V184H140Z" fill="#744628"/><path d="M34 142H166" stroke="#744628" stroke-width="4"/>
      <path d="M52 40V88M52 104V184M148 42V88M148 104V184" stroke="#e0b04f" stroke-width="10"/><rect x="86" y="96" width="28" height="34" rx="4" fill="#f0c25c"/><circle cx="100" cy="110" r="5" fill="#4a2d1e"/><path d="M100 110V121" stroke="#4a2d1e" stroke-width="5"/>`, "Un cofre abierto"),
    reloj: wrap(`${shadow(80)}
      <path d="M58 190L74 44L100 14L132 46L142 190Z" fill="#8fa3a0"/><path d="M100 14L132 46L142 190H112Z" fill="#5f7675"/><path d="M66 48L100 6L140 50Z" fill="#a8432f"/><path d="M100 6L140 50H112Z" fill="#74281f"/>
      <circle cx="102" cy="88" r="28" fill="#f4ead8"/><circle cx="102" cy="88" r="28" fill="none" stroke="#3f5253" stroke-width="6"/><path d="M102 88V68M102 88L97 72" stroke="#1c2b2e" stroke-width="5" stroke-linecap="round"/><circle cx="102" cy="88" r="4" fill="#e8604a"/>
      <path d="M88 150Q100 130 114 150V178H86Z" fill="#263b3d"/><path d="M4 178Q50 154 98 174Q150 156 196 178V198H4Z" fill="#4c4a35"/><path d="M4 184Q50 164 98 182Q150 166 196 184V198H4Z" fill="#37382b"/>`, "Una torre de reloj hundida en el barro"),
    linde: wrap(`<path d="M20 192Q46 120 34 0H88Q82 110 108 192Z" fill="#7a5a44"/><path d="M66 0H88Q82 110 108 192H74Q56 100 66 0Z" fill="#533a2e"/><path d="M140 192Q152 100 146 0H190Q186 110 200 192Z" fill="#4a3a35"/>
      <path d="M40 60h26M42 70h18M40 104l8 8 14-16M44 134h28" stroke="#e8d3ae" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M76 52Q104 40 116 18" stroke="#7a5a44" stroke-width="12" fill="none" stroke-linecap="round"/>
      <circle cx="120" cy="150" r="34" fill="#ffd98a" opacity=".28"/><path d="M120 118Q138 140 133 156Q128 172 118 171Q102 167 107 149Q112 146 115 151Q120 138 120 118Z" fill="#ff9a3d"/><path d="M120 144Q128 157 123 166Q115 168 114 160Q119 157 120 144Z" fill="#fff0b8"/>`, "Árboles con promesas talladas y una brasa encendida"),
  };

  const I = (p) => `<svg class="i" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${p}</svg>`;
  const icons = {
    attack: I('<path d="M20 4l-1 5L9 18l-3-3L15 5zM4 13l7 7M7 17l-3 3"/>'),
    magic: I('<path d="M12 3l2 6 6 2-6 2-2 7-2-7-6-2 6-2zM19 3v4M17 5h4"/>'),
    defend: I('<path d="M12 3l8 3v5c0 5-3 8-8 10-5-2-8-5-8-10V6z"/>'),
    potion: I('<path d="M10 3h4M11 3v5l-5 8a3 3 0 0 0 3 5h6a3 3 0 0 0 3-5l-5-8V3M8 15h8"/>'),
    energy: I('<path d="M12 3c4 5 6 7 6 11a6 6 0 0 1-12 0c0-2 1-3 2-4 1 1 2 2 2 2 1-3 2-5 2-9z" fill="currentColor"/>'),
    camp: I('<path d="M12 4L3 19h18zM12 11l-4 8M12 11l4 8"/>'),
    map: I('<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2zM9 4v14M15 6v14"/>'),
    hero: I('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-5 3-8 8-8s8 3 8 8"/>'),
    check: I('<path d="M5 13l4 4L19 7" stroke-width="3"/>'),
    fight: I('<path d="M4 4l5 1 11 11-3 3L6 8zM20 4l-5 1-3 3M9 12l-5 5 3 3 5-5M4 20l2-2M18 18l2 2"/>'),
    chest: I('<path d="M4 11V8a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v3zM4 11h16v8H4zM12 10v4"/>'),
    story: I('<path d="M6 4h12v16H8a2 2 0 0 1-2-2zM10 8h5M10 12h5"/>'),
    boss: I('<path d="M4 18h16M4 15L3 6l5 4 4-6 4 6 5-4-1 9z"/>'),
    lock: I('<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
    fuerza: I('<path d="M6 7v10M3 9v6M18 7v10M21 9v6M6 12h12"/>'),
    magia: I('<path d="M12 6c-2-2-5-2-9-2v14c4 0 7 0 9 2 2-2 5-2 9-2V4c-4 0-7 0-9 2zM12 6v14"/>'),
    vida: I('<path d="M12 20S4 15 4 9a4 4 0 0 1 8-2 4 4 0 0 1 8 2c0 6-8 11-8 11z"/>'),
    voluntad: I('<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M6 6l1 1M17 17l1 1M18 6l-1 1M7 17l-1 1"/>'),
  };

  const pine = (x, y, h, a, b) => { const w = h * 0.24; return `<path d="M${x} ${y - h}L${x + w} ${y}H${x - w}Z" fill="${a}"/><path d="M${x} ${y - h}L${x + w} ${y}H${x + w * 0.15}Z" fill="${b}"/>`; };
  const row = (n, y, h, a, b, k) => Array.from({ length: n }, (_, i) => pine((i + 0.5) * (600 / n) + ((i * k) % 17) - 8, y, h * (0.75 + ((i * k) % 10) / 22), a, b)).join("");
  // fuego: 0 a 4 hábitos hechos hoy
  function scene(kind, fire = 0) {
    const f = 0.55 + fire * 0.24;
    return `<svg class="scene" viewBox="0 0 600 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
      <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${kind === "boss" ? "#5b2540" : "#2d6f78"}"/><stop offset="1" stop-color="${kind === "boss" ? "#e8745a" : "#f5bd9d"}"/></linearGradient></defs>
      <path d="M0 0H600V400H0Z" fill="url(#sky)"/><circle cx="410" cy="112" r="38" fill="#fff0d0"/>
      <path d="M0 230Q90 120 180 200Q260 110 360 196Q450 130 600 220V400H0Z" fill="#7fa3a0"/><path d="M0 262Q150 190 300 250Q460 190 600 256V400H0Z" fill="#5a8a88"/>
      ${row(17, 300, 120, "#3f7674", "#326361", 7)}<path d="M0 288Q160 262 320 290T600 282V330H0Z" fill="#f5cdb5" opacity=".42"/>
      ${row(11, 336, 170, "#225653", "#194543", 13)}<path d="M0 326Q300 300 600 326V400H0Z" fill="#123a3a"/>
      ${pine(20, 392, 300, "#0e2f31", "#0a2527")}${pine(586, 396, 330, "#0e2f31", "#0a2527")}
      ${kind === "camp" ? `<g transform="translate(400 366)"><ellipse rx="${70 + fire * 26}" ry="${13 + fire * 4}" fill="#ff9a3d" opacity=".32"/><g transform="scale(${f})" class="flame"><path d="M0-92Q46-42 34-8Q22 14-6 12Q-44 4-32-36Q-20-44-12-30Q2-54 0-92Z" fill="#ff7a33"/><path d="M2-56Q26-24 16-4Q6 10-8 6Q-24-2-16-22Q-6-26-4-18Q4-32 2-56Z" fill="#ffc85a"/><path d="M0-26Q12-10 5 1Q-6 6-8-4Q-2-10 0-26Z" fill="#fff3c4"/></g><path d="M-38 8L36 20M38 8L-36 20" stroke="#5e3b2a" stroke-width="13" stroke-linecap="round"/></g>
        <path d="M96 372L170 262L250 372Z" fill="#d9c29a"/><path d="M170 262L250 372H196Z" fill="#a98d68"/><path d="M170 290L190 372H146Z" fill="#43372c"/>` : ""}
    </svg>`;
  }
  function trail(W, done) {
    const p = (n) => `${n.x * 4} ${(100 - n.y) * 11}`;
    let trees = "";
    for (let i = 0; i < 64; i++) {
      const x = (i * 97) % 400, y = 60 + ((i * 53) % 64) * 16.6;
      if (W.nodes.some((n) => Math.hypot(n.x * 4 - x, (100 - n.y) * 11 - y + 30) < 62)) continue;
      trees += pine(x, y, 52 + ((i * 7) % 26), i % 3 ? "#2c6863" : "#3b7b73", i % 3 ? "#1f514e" : "#2c6460");
    }
    const lines = W.nodes.flatMap((n) => n.needs.map((id) => {
      const a = W.nodes.find((m) => m.id === id), on = done.includes(id);
      return `<path d="M${p(a)}L${p(n)}" stroke="${on ? "#f5cdb5" : "#4d8a84"}" stroke-width="7" stroke-linecap="round" stroke-dasharray="${on ? "none" : "1 14"}"/>`;
    })).join("");
    return `<svg class="trail" viewBox="0 0 400 1100" preserveAspectRatio="none" aria-hidden="true">${lines}<g>${trees}</g></svg>`;
  }
  return { people, icons, scene, trail };
})();
