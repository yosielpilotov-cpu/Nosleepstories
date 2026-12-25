// LAS REGLAS: funciones puras, sin pantalla ni textos. Reciben un estado y devuelven otro nuevo.
globalThis.RULES = (() => {
  const SKILLS = ["fuerza", "magia", "vida", "voluntad"];
  const MAX_POTIONS = 5;
  const copy = (s) => JSON.parse(JSON.stringify(s));
  const node = (W, id) => W.nodes.find((n) => n.id === id);
  const int = (v, min, d) => (Number.isFinite(v) ? Math.max(min, Math.floor(v)) : d);

  const fresh = () => ({
    v: 1, rev: 0, seen: false, energy: 2, potions: 1,
    xp: { fuerza: 0, magia: 0, vida: 0, voluntad: 0 },
    days: {}, done: [], battle: null,
  });

  // Lo guardado puede venir de otra versión o estar dañado: se rescata lo válido.
  function hydrate(raw, W) {
    const s = fresh();
    if (!raw || typeof raw !== "object") return s;
    s.rev = int(raw.rev, 0, 0);
    s.seen = !!raw.seen;
    s.energy = int(raw.energy, 0, s.energy);
    s.potions = Math.min(MAX_POTIONS, int(raw.potions, 0, s.potions));
    for (const k of SKILLS) s.xp[k] = int(raw.xp?.[k], 0, 0);
    for (const [d, list] of Object.entries(raw.days || {}))
      if (/^\d{4}-\d\d-\d\d$/.test(d) && Array.isArray(list))
        s.days[d] = W.habits.map((h) => h.id).filter((id) => list.includes(id));
    if (Array.isArray(raw.done)) s.done = W.nodes.map((n) => n.id).filter((id) => raw.done.includes(id));
    const b = raw.battle, n = b && node(W, b.node);
    if (n?.enemy && [b.hp, b.mana, b.foe, b.turn].every(Number.isFinite) && b.hp > 0 && b.foe > 0)
      s.battle = { node: n.id, hp: int(b.hp, 1, 1), mana: int(b.mana, 0, 0), foe: int(b.foe, 1, 1), turn: int(b.turn, 0, 0) };
    return s;
  }

  const dayKey = (d = new Date()) =>
    `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;

  // Subir de nivel cuesta 1, 2, 3, 3, 3... veces el hábito.
  function level(xp) {
    let lvl = 1, need = 1, have = xp;
    while (have >= need) { have -= need; lvl++; need = Math.min(3, lvl); }
    return { lvl, have, need };
  }
  function stats(s) {
    const l = (k) => level(s.xp[k]).lvl;
    return {
      maxHp: 20 + 5 * l("vida"), maxMana: 1 + l("voluntad"),
      hit: 2 + 2 * l("fuerza"), spell: 4 + 3 * l("magia"),
      block: Math.min(0.9, 0.6 + 0.05 * l("voluntad")),
    };
  }

  const isDone = (s, id, day) => (s.days[day] || []).includes(id);
  const canUndo = (s) => s.energy > 0;
  function toggleHabit(s0, W, id, day) {
    const h = W.habits.find((x) => x.id === id);
    if (!h) return s0;
    const s = copy(s0), list = s.days[day] || [];
    if (list.includes(id)) {
      if (!canUndo(s)) return s0; // esa energía ya se gastó
      s.days[day] = list.filter((x) => x !== id);
      if (!s.days[day].length) delete s.days[day];
      s.xp[h.skill] = Math.max(0, s.xp[h.skill] - 1);
      s.energy--;
    } else {
      s.days[day] = [...list, id];
      s.xp[h.skill]++;
      s.energy++;
    }
    return s;
  }

  // "locked" | "gated" | "tired" | "open" | "again" | "finished"
  function nodeState(s, W, id) {
    const n = node(W, id);
    if (s.done.includes(id)) return n.kind !== "fight" ? "finished" : s.energy ? "again" : "tired";
    if (n.needs.length && !n.needs.some((x) => s.done.includes(x))) return "locked";
    if (n.gate && Object.entries(n.gate).some(([k, v]) => level(s.xp[k]).lvl < v)) return "gated";
    return s.energy ? "open" : "tired";
  }

  function enter(s0, W, id) {
    if (s0.battle || !["open", "again"].includes(nodeState(s0, W, id))) return s0;
    const s = copy(s0), n = node(W, id);
    s.energy--;
    if (n.enemy) {
      const st = stats(s);
      s.battle = { node: id, hp: st.maxHp, mana: st.maxMana, foe: W.enemies[n.enemy].hp, turn: 0 };
    } else {
      s.done.push(id);
      if (n.potions) s.potions = Math.min(MAX_POTIONS, s.potions + n.potions);
    }
    return s;
  }

  const foeOf = (s, W) => W.enemies[node(W, s.battle.node).enemy];
  const intent = (s, W) => { const p = foeOf(s, W).pattern; return p[s.battle.turn % p.length]; };

  // action: "attack" | "magic" | "defend" | "potion". Devuelve { s, events, result }.
  function act(s0, W, action, rng = Math.random) {
    const no = { s: s0, events: [], result: null };
    if (!s0.battle) return no;
    if (action === "magic" && s0.battle.mana < 1) return no;
    if (action === "potion" && s0.potions < 1) return no;
    const s = copy(s0), b = s.battle, st = stats(s), foe = foeOf(s, W), events = [];
    const roll = () => Math.floor(rng() * 3);
    const strike = (base, skill) => {
      const weak = foe.weak === skill, dmg = Math.round((base + roll()) * (weak ? 1.5 : 1));
      b.foe = Math.max(0, b.foe - dmg);
      events.push({ who: "hero", type: skill, dmg, weak });
    };
    if (action === "attack") strike(st.hit, "fuerza");
    else if (action === "magic") { b.mana--; strike(st.spell, "magia"); }
    else if (action === "defend") { b.mana = Math.min(st.maxMana, b.mana + 1); events.push({ who: "hero", type: "defend" }); }
    else if (action === "potion") {
      const heal = Math.min(st.maxHp - b.hp, Math.ceil(st.maxHp / 2));
      s.potions--; b.hp += heal; events.push({ who: "hero", type: "potion", heal });
    } else return no;

    if (b.foe <= 0) {
      const again = s.done.includes(b.node), before = s.potions;
      if (again) s.potions = Math.min(MAX_POTIONS, s.potions + 1);
      else s.done.push(b.node);
      const id = b.node;
      s.battle = null;
      return { s, events, result: { win: true, node: id, again, potion: s.potions > before } };
    }
    const move = intent(s, W);
    if (move === "rest") events.push({ who: "foe", type: "rest" });
    else {
      let dmg = foe.atk + roll();
      if (move === "heavy") dmg = Math.round(dmg * 2.2);
      if (action === "defend") dmg = Math.max(1, Math.round(dmg * (1 - st.block)));
      b.hp = Math.max(0, b.hp - dmg);
      events.push({ who: "foe", type: move, dmg, blocked: action === "defend" });
    }
    b.turn++;
    if (b.hp <= 0) { const id = b.node; s.battle = null; return { s, events, result: { win: false, node: id } }; }
    return { s, events, result: null };
  }
  const flee = (s0) => { const s = copy(s0); s.battle = null; return s; };

  return { SKILLS, MAX_POTIONS, fresh, hydrate, dayKey, level, stats, isDone, canUndo, toggleHabit, nodeState, enter, intent, act, flee, node };
})();
