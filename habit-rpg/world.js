// EL MUNDO: todo el texto y los datos de la historia. Para cambiar el lore se edita SOLO este archivo.
// (Mundo provisional.)
globalThis.WORLD = {
  title: "La última brasa",
  zone: "Bosque de la Bruma",
  intro: "La Bruma cubrió el valle el día que todos dijeron «mañana». Tú guardas la última brasa, y solo arde con lo que haces de verdad, en tu vida.",
  habits: [
    { id: "ejercicio", name: "Ejercicio", hint: "Mover el cuerpo 20 minutos", skill: "fuerza" },
    { id: "leer", name: "Leer o estudiar", hint: "Al menos 15 minutos", skill: "magia" },
    { id: "dormir", name: "Dormir bien", hint: "7 horas o más anoche", skill: "vida" },
    { id: "meditar", name: "Meditar", hint: "5 minutos de calma", skill: "voluntad" },
  ],
  skills: {
    fuerza: { name: "Fuerza", does: "Golpes más duros" },
    magia: { name: "Magia", does: "Hechizos más fuertes" },
    vida: { name: "Vida", does: "Aguantas más daño" },
    voluntad: { name: "Voluntad", does: "Más maná y mejor defensa" },
  },
  // pattern: lo que hace el enemigo, en orden y en bucle. weak: skill que le hace 50% más.
  enemies: {
    perezoso: { name: "Perezoso de Musgo", hp: 26, atk: 4, pattern: ["rest", "hit", "heavy"], weak: "magia", tip: "Lento y mullido. La magia lo quema mejor que la espada." },
    cuervo: { name: "Cuervo Distractor", hp: 36, atk: 5, pattern: ["hit", "hit", "heavy"], weak: "fuerza", tip: "Tiene mil cosas brillantes que enseñarte. Un golpe directo lo calla." },
    espectro: { name: "Espectro del Desvelo", hp: 48, atk: 7, pattern: ["hit", "rest", "heavy"], weak: "magia", tip: "Se alimenta de las noches sin dormir. El acero casi lo atraviesa." },
    rey: { name: "El Rey Después", hp: 80, atk: 7, pattern: ["hit", "heavy", "rest", "hit", "hit", "heavy"], weak: null, tip: "Lleva cien años a punto de levantarse del trono." },
  },
  // x: 0-100 de ancho; y: 0-100 desde abajo. needs: basta con haber pasado UNO.
  nodes: [
    { id: "linde", kind: "story", name: "La linde", x: 50, y: 6, needs: [], text: "Los árboles más viejos tienen nombres tallados. Son promesas: «empiezo el lunes», «el mes que viene». La Bruma nace de ahí, de cada una. Tu brasa da un latido y el camino se abre." },
    { id: "claro", kind: "fight", enemy: "perezoso", name: "Claro dormido", x: 28, y: 17, needs: ["linde"] },
    { id: "cofre1", kind: "chest", name: "Cofre del leñador", x: 74, y: 25, needs: ["claro"], potions: 2, text: "Dentro hay dos frascos rojos y una nota: «Los guardé para cuando estuviera listo. Nunca lo estuve. Úsalos tú»." },
    { id: "ermita", kind: "story", npc: true, name: "La ermitaña Alba", x: 24, y: 33, needs: ["claro"], text: "«No te hace falta ser fuerte hoy», dice Alba sin levantar la vista del fuego. «Te hace falta volver mañana. El que manda aquí no le teme a los fuertes. Le teme a los que vuelven»." },
    { id: "nido", kind: "fight", enemy: "cuervo", name: "Nido brillante", x: 55, y: 43, needs: ["cofre1", "ermita"] },
    { id: "ruina", kind: "story", name: "Reloj hundido", x: 80, y: 53, needs: ["nido"], text: "Un reloj de torre asoma del barro, parado a un minuto de las doce. Al acercar la brasa, la aguja tiembla y avanza un solo minuto. Lejos, algo enorme se despierta y cambia de postura." },
    { id: "sendero", kind: "fight", enemy: "espectro", name: "Sendero en vela", x: 36, y: 60, needs: ["nido"] },
    { id: "cofre2", kind: "chest", name: "Altar olvidado", x: 70, y: 70, needs: ["sendero", "ruina"], potions: 2, text: "Alguien dejó dos frascos y una vela encendida. La cera aún está blanda. No eres la única persona que ha vuelto a este bosque." },
    { id: "puente", kind: "fight", enemy: "espectro", name: "Puente sin sueño", x: 34, y: 79, needs: ["cofre2"] },
    { id: "trono", kind: "boss", enemy: "rey", name: "Trono del Rey Después", x: 54, y: 91, needs: ["puente"], gate: { fuerza: 3, voluntad: 3 } },
  ],
  ending: "El Rey levanta la mano para decir «mañana», y por primera vez nadie le espera. La Bruma se retira del bosque. Más allá, el valle sigue gris, pero tu brasa ya no es la última: en las colinas se encienden otras.",
};
