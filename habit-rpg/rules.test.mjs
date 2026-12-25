// node --test habit-rpg/
import test from "node:test";
import assert from "node:assert/strict";
import "./world.js";
import "./rules.js";
const W = globalThis.WORLD, R = globalThis.RULES, D = "2026-01-05", mid = () => 0.5;
const at = (xp, extra = {}) => ({ ...R.fresh(), xp: { fuerza: xp, magia: xp, vida: xp, voluntad: xp }, ...extra });
const before = (id) => W.nodes.slice(0, W.nodes.findIndex((n) => n.id === id)).map((n) => n.id);

test("un hábito da 1 de energía y sube su habilidad, una vez por día", () => {
  const s = R.toggleHabit(R.fresh(), W, "ejercicio", D);
  assert.equal(s.energy, 3); assert.equal(s.xp.fuerza, 1); assert.equal(R.level(1).lvl, 2);
  assert.ok(R.isDone(s, "ejercicio", D)); assert.ok(!R.isDone(s, "ejercicio", "2026-01-06"));
});
test("desmarcar lo deja como estaba, pero no si la energía ya se gastó", () => {
  const s = R.toggleHabit(R.fresh(), W, "leer", D);
  assert.deepEqual(R.toggleHabit(s, W, "leer", D), R.fresh());
  const spent = { ...s, energy: 0 };
  assert.equal(R.toggleHabit(spent, W, "leer", D), spent);
});
test("niveles: cuestan 1, 2, 3, 3", () => {
  assert.deepEqual([0, 1, 3, 6, 9].map((x) => R.level(x).lvl), [1, 2, 3, 4, 5]);
});
test("la fecha es la local", () => assert.equal(R.dayKey(new Date(2026, 0, 5, 23, 59)), D));
test("sin energía no se explora", () => {
  const s = { ...R.fresh(), energy: 0 };
  assert.equal(R.nodeState(s, W, "linde"), "tired"); assert.equal(R.enter(s, W, "linde"), s);
});
test("los lugares se abren en orden y el jefe pide nivel", () => {
  assert.equal(R.nodeState(R.fresh(), W, "claro"), "locked");
  assert.equal(R.nodeState(at(0, { done: before("trono") }), W, "trono"), "gated");
  assert.equal(R.nodeState(at(3, { done: before("trono") }), W, "trono"), "open");
});
test("defender reduce el golpe fuerte y devuelve maná", () => {
  const s = at(0, { battle: { node: "claro", hp: 25, mana: 0, foe: 18, turn: 2 } });
  const open = R.act(s, W, "attack", mid).s.battle, safe = R.act(s, W, "defend", mid).s.battle;
  assert.ok(safe.hp > open.hp); assert.equal(safe.mana, 1);
});
test("sin maná o sin pociones no se pierde el turno", () => {
  const s = at(0, { potions: 0, battle: { node: "claro", hp: 9, mana: 0, foe: 18, turn: 1 } });
  assert.equal(R.act(s, W, "magic").s, s); assert.equal(R.act(s, W, "potion").s, s);
});
test("perder no quita progreso", () => {
  const s = at(2, { done: ["linde"], battle: { node: "claro", hp: 1, mana: 0, foe: 18, turn: 2 } });
  const r = R.act(s, W, "attack", mid);
  assert.equal(r.result.win, false); assert.equal(r.s.battle, null);
  assert.deepEqual(r.s.xp, s.xp); assert.deepEqual(r.s.done, s.done);
});
test("un guardado dañado no rompe el juego", () => {
  for (const bad of [null, 3, "x", {}, { xp: { fuerza: "9" }, days: { "<b>": ["leer"], [D]: ["leer", "nada"] }, done: ["zzz"], battle: { node: "linde" } }]) {
    const s = R.hydrate(bad, W); assert.equal(s.xp.fuerza, 0); assert.equal(s.battle, null); assert.deepEqual(s.done, []);
  }
  const s = at(2, { rev: 7, done: ["linde"], days: { [D]: ["leer"] } });
  assert.deepEqual(R.hydrate(JSON.parse(JSON.stringify(s)), W), s);
});

// Equilibrio: un jugador que lee la intención del enemigo.
function winRate(id, xp, potions, N = 400) {
  let w = 0;
  for (let i = 0; i < N; i++) {
    let s = R.enter(at(xp, { potions, energy: 1, done: before(id) }), W, id), r;
    do {
      const b = s.battle, st = R.stats(s), next = R.intent(s, W);
      const a = b.hp < st.maxHp * 0.35 && s.potions ? "potion" : next === "heavy" ? "defend" : b.mana && W.enemies[R.node(W, id).enemy].weak !== "fuerza" ? "magic" : "attack";
      r = R.act(s, W, a); s = r.s;
    } while (!r.result);
    w += r.result.win;
  }
  return w / N;
}
test("equilibrio", () => {
  const t = { "claro día 1": winRate("claro", 0, 1), "nido xp2": winRate("nido", 2, 1), "sendero xp2": winRate("sendero", 2, 1), "sendero xp0": winRate("sendero", 0, 0), "jefe xp3": winRate("trono", 3, 3), "jefe xp3 sin pociones": winRate("trono", 3, 0), "jefe xp6": winRate("trono", 6, 3) };
  console.log(t);
  assert.ok(t["claro día 1"] > 0.95); assert.ok(t["nido xp2"] > 0.85); assert.ok(t["sendero xp2"] > 0.7);
  assert.ok(t["jefe xp3"] > 0.5); assert.ok(t["jefe xp6"] > 0.9);
  assert.ok(t["jefe xp3 sin pociones"] < 0.9, "el jefe debe imponer");
});
test("solo pulsar atacar no basta contra el espectro ni el rey", () => {
  for (const [id, xp] of [["sendero", 2], ["trono", 6]]) {
    let w = 0;
    for (let i = 0; i < 200; i++) {
      let s = R.enter(at(xp, { energy: 1, done: before(id) }), W, id), r;
      do { r = R.act(s, W, "attack"); s = r.s; } while (!r.result);
      w += r.result.win;
    }
    assert.ok(w < 60, `${id}: ${w}/200`);
  }
});
