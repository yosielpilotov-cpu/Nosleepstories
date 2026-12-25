// LA PANTALLA: dibuja el estado y pasa cada toque a las reglas.
{
  const W = WORLD, R = RULES, A = ART, $ = (s) => document.querySelector(s);
  const KEY = "ultima-brasa-v1";
  let S = R.fresh(), tab = "camp", log = "", shown = "", busy = false;

  // ---- Guardado: este dispositivo al instante, y la cuenta cuando está disponible ----
  let cloud = null, cloudReady = false, cloudRev = -1, writing = false;
  const local = () => { try { return JSON.parse(localStorage.getItem(KEY)); } catch { return null; } };
  function keep() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch {} }
  async function push() {
    if (!cloud || !cloudReady || writing || S.rev <= cloudRev) return;
    writing = true;
    const rev = S.rev;
    try { await cloud.set(JSON.parse(JSON.stringify(S))); cloudRev = Math.max(cloudRev, rev); writing = false; push(); }
    catch { writing = false; setTimeout(push, 15000); }
  }
  function save(next) { if (next === S) return false; S = next; S.rev++; keep(); push(); return true; }
  async function connect() {
    try {
      const [db, user] = await Promise.all([window.claude?.use?.("db"), window.claude?.use?.("user")]);
      const id = db && user && (await user.id());
      if (!id) return;
      cloud = db.doc(`data/users/${id}/save`);
      cloud.onSnapshot((snap) => {
        if (snap.metadata?.fromCache) return; // aún no es la respuesta real
        cloudReady = true;
        if (snap.exists) {
          const remote = R.hydrate(snap.data(), W);
          cloudRev = Math.max(cloudRev, remote.rev);
          if (remote.rev > S.rev) { S = remote; log = ""; keep(); closeSheet(); draw(true); }
        }
        push();
      }, () => {});
    } catch {}
  }

  // ---- Piezas ----
  const today = () => R.dayKey();
  const pct = (a, b) => Math.max(0, Math.min(100, (100 * a) / b));
  const bar = (a, b, c = "") => `<div class="bar ${c}"><i style="width:${pct(a, b)}%"></i></div>`;
  let toastT;
  function toast(t) { const e = $("#toast"); e.textContent = t; e.classList.add("on"); clearTimeout(toastT); toastT = setTimeout(() => e.classList.remove("on"), 2400); }
  function sheet(html) { $("#toast").classList.remove("on"); const e = $("#sheet"); e.innerHTML = `<div class="card" role="dialog" aria-modal="true">${html}</div>`; e.hidden = false; e.querySelector("button")?.focus({ preventScroll: true }); }
  function closeSheet() { $("#sheet").hidden = true; }

  function camp() {
    const n = (S.days[today()] || []).length, won = S.done.includes("trono");
    const lead = ["El fuego está bajo. Lo que hagas hoy lo aviva.", "La brasa prende.", "El fuego crece.", "Casi alumbra todo el claro.", "El fuego arde al máximo. Buen día."][n];
    return `<div class="camp">${A.scene("camp", n)}<div class="hero">${A.people.heroe}</div></div>
      <div class="pad"><h2>¿Qué hiciste hoy?</h2><p class="lead">${lead}</p>
      ${W.habits.map((h) => { const on = R.isDone(S, h.id, today()); return `<button class="habit" data-habit="${h.id}" aria-pressed="${on}"><span class="box">${A.icons.check}</span><span><b>${h.name}</b><small>${h.hint}</small></span><span class="gain">+1 ${W.skills[h.skill].name}<br>+1 energía</span></button>`; }).join("")}
      <button class="go camp-go" data-tab="map">${won ? "Volver al bosque" : S.energy ? "Explorar" : "Ver el mapa"}</button></div>`;
  }
  function map() {
    return `<div class="map">${A.trail(W, S.done)}${W.nodes.map((n) => {
      const st = R.nodeState(S, W, n.id), done = S.done.includes(n.id), now = !done && st !== "locked";
      const icon = done && n.kind !== "fight" ? "check" : st === "locked" ? "lock" : n.kind;
      return `<button class="node k-${n.kind} ${done ? "done" : now ? "now" : "locked"}" style="left:${n.x}%;top:${100 - n.y}%" data-node="${n.id}"><i>${A.icons[icon]}</i><span>${n.name}</span></button>`;
    }).join("")}</div>`;
  }
  function hero() {
    const names = ["D", "L", "M", "X", "J", "V", "S"], st = R.stats(S);
    const week = Array.from({ length: 7 }, (_, i) => { const d = new Date(); d.setHours(12); d.setDate(d.getDate() - 6 + i); const c = (S.days[R.dayKey(d)] || []).length; return `<div><i role="img" aria-label="${c} hábitos"><b style="height:${c * 25}%"></b></i>${names[d.getDay()]}</div>`; }).join("");
    const pages = W.nodes.filter((n) => n.text && S.done.includes(n.id));
    return `<div class="pad"><h2>Tu héroe</h2><p class="lead">${st.maxHp} de vida, ${st.maxMana} de maná, golpe ${st.hit}, hechizo ${st.spell}</p>
      ${R.SKILLS.map((k) => { const l = R.level(S.xp[k]), h = W.habits.find((x) => x.skill === k), left = l.need - l.have; return `<div class="skill">${A.icons[k]}<strong>${W.skills[k].name}</strong><em>${l.lvl}</em><small>${W.skills[k].does}. ${h.name}: ${left} ${left === 1 ? "vez" : "veces"} más para subir.${bar(l.have, l.need, "xp")}</small></div>`; }).join("")}
      <h3>Tus últimos 7 días</h3><div class="week">${week}</div>
      <h3>Diario</h3>${pages.length ? pages.map((n) => `<details><summary>${n.name}</summary><p>${n.text}</p></details>`).join("") : `<p class="lead">Aquí se guarda cada pedazo de historia que encuentres en el bosque.</p>`}
      <button class="plain" data-do="reset" style="margin-top:20px">Empezar de nuevo</button></div>`;
  }
  const foeNow = () => W.enemies[R.node(W, S.battle.node).enemy];
  function fight() {
    const b = S.battle, f = foeNow(), st = R.stats(S), move = R.intent(S, W);
    const say = { rest: "Está distraído: ataca ahora", hit: "Va a golpear", heavy: "¡Prepara un golpe brutal! Defiende" }[move];
    return `<div class="fight"><div class="arena">${A.scene(R.node(W, b.node).kind)}
      <div class="foe" id="foe">${A.people[R.node(W, b.node).enemy]}</div><div class="hero" id="me">${A.people.heroe}</div>
      <div class="foebar"><div><b>${f.name}</b><span>${b.foe} / ${f.hp}</span></div>${bar(b.foe, f.hp)}<p class="intent ${move}">${say}</p></div></div>
      <div class="panel"><div class="mine"><div><b>Vida</b><span>${b.hp} / ${st.maxHp}</span></div><div><b>Maná</b><span>${b.mana} / ${st.maxMana}</span></div>${bar(b.hp, st.maxHp)}${bar(b.mana, st.maxMana, "mana")}</div>
      <p class="log" aria-live="polite">${log || f.tip}</p>
      <div class="acts"><button data-act="attack">${A.icons.attack}Atacar<small>Usa tu Fuerza</small></button>
        <button data-act="magic" ${b.mana ? "" : "disabled"}>${A.icons.magic}Magia<small>Gasta 1 de maná</small></button>
        <button data-act="defend">${A.icons.defend}Defender<small>+1 de maná</small></button>
        <button data-act="potion" ${S.potions ? "" : "disabled"}>${A.icons.potion}Poción<small>Te ${S.potions === 1 ? "queda" : "quedan"} ${S.potions}</small></button></div>
      <button class="plain" data-do="flee">Retirarse</button></div></div>`;
  }

  function draw(reset) {
    const v = S.battle ? "fight" : tab, top = $("#view").scrollTop, focus = document.activeElement;
    const mark = focus?.closest?.("#view,#tabs") && Object.entries(focus.dataset || {})[0];
    $("#where").textContent = { camp: W.title, map: W.zone, hero: W.title, fight: S.battle && R.node(W, S.battle.node).name }[v];
    $("#purse").innerHTML = `<span class="e" role="img" aria-label="${S.energy} de energía">${A.icons.energy}${S.energy}</span><span role="img" aria-label="${S.potions} pociones">${A.icons.potion}${S.potions}</span>`;
    $("#view").innerHTML = { camp, map, hero, fight }[v]();
    $("#tabs").hidden = v === "fight";
    $("#tabs").innerHTML = [["camp", "Campamento"], ["map", "Mapa"], ["hero", "Héroe"]].map(([k, t]) => `<button data-tab="${k}" ${k === tab ? 'aria-current="page"' : ""}>${A.icons[k]}${t}</button>`).join("");
    if (v !== shown || reset) {
      const at = v === "map" && [...document.querySelectorAll(".node.now")].pop();
      if (v === "map") $("#view").scrollTop = at ? at.offsetTop - $("#view").clientHeight * 0.5 : 0; else $("#view").scrollTop = 0;
    } else $("#view").scrollTop = top;
    shown = v;
    if (mark) $(`[data-${mark[0]}="${mark[1]}"]`)?.focus({ preventScroll: true });
  }

  // ---- Acciones ----
  const back = `<button class="go" data-do="close">Seguir</button>`;
  function openNode(id) {
    const n = R.node(W, id), st = R.nodeState(S, W, id), f = n.enemy && W.enemies[n.enemy], done = S.done.includes(id);
    if (st === "locked") return toast("Aún no hay camino hasta aquí.");
    if (st === "finished") return n.text ? sheet(`<h2>${n.name}</h2><p>${n.text}</p>${back}`) : sheet(`<h2>${n.name}</h2><p>${W.ending}</p>${back}`);
    const pic = n.enemy || (n.npc ? "ermitana" : n.kind === "chest" ? "cofre" : n.id === "ruina" ? "reloj" : "linde");
    const gate = n.gate ? `<div class="need">${Object.entries(n.gate).map(([k, v]) => `<span>${A.icons[k]}${W.skills[k].name} ${R.level(S.xp[k]).lvl} de ${v}</span>`).join("")}</div>` : "";
    const info = f ? `<p>${f.tip}</p>${f.weak ? `<p class="need">Débil contra ${W.skills[f.weak].name}</p>` : ""}${done ? "<p>Ya venciste aquí. Si vuelves a ganar, te llevas una poción (máximo 5).</p>" : ""}` : `<p>${n.kind === "chest" ? "Algo suena dentro." : n.npc ? "Hay alguien junto a un fuego pequeño." : "Tu brasa late más fuerte cerca de este sitio."}</p>`;
    const act = st === "gated" ? `<p>El Rey ni te mira todavía. Entrena esto en tu vida y vuelve.</p><button class="go" data-do="close">Volveré</button>`
      : st === "tired" ? `<p>Te falta energía. Cumple un hábito para ganarla.</p><button class="go" data-tab="camp">Ir al campamento</button>`
      : `<button class="go" data-enter="${id}">${f ? "Pelear" : n.kind === "chest" ? "Abrir" : "Acercarse"} (1 energía)</button>`;
    sheet(`<div class="pic">${A.people[pic]}</div><h2>${n.name}</h2>${info}${gate}${act}<button class="plain" data-do="close">Cerrar</button>`);
  }
  function enter(id) {
    const n = R.node(W, id); log = "";
    if (!save(R.enter(S, W, id))) return;
    if (n.enemy) { closeSheet(); return draw(true); }
    draw(true);
    sheet(`<h2>${n.name}</h2><p>${n.text}</p>${n.potions ? `<p class="need">+${n.potions} pociones (llevas ${S.potions})</p>` : ""}${back}`);
  }
  function pop(at, text) { const e = document.createElement("div"); e.className = "pop"; e.textContent = text; at?.append(e); at?.classList.add("hurt"); }
  function play(action) {
    if (busy) return;
    const foe = foeNow(), was = R.node(W, S.battle.node), r = R.act(S, W, action);
    if (!r.events.length) return;
    log = r.events.map((e) => e.who === "hero"
      ? { fuerza: `Golpeas: ${e.dmg} de daño.`, magia: `Lanzas fuego: ${e.dmg} de daño.`, defend: "Levantas la guardia.", potion: `Recuperas ${e.heal} de vida.` }[e.type] + (e.weak ? " ¡Le duele!" : "")
      : e.type === "rest" ? `${foe.name} mira a otro lado.` : `${e.blocked ? "Bloqueas y solo recibes" : e.type === "heavy" ? "¡Golpe brutal! Recibes" : "Recibes"} ${e.dmg}.`).join(" ");
    save(r.s);
    const pops = () => { for (const e of r.events) if (e.dmg != null) pop($(e.who === "hero" ? "#foe" : "#me"), `-${e.dmg}`); else if (e.heal) pop($("#me"), `+${e.heal}`); };
    if (!r.result) { draw(); return pops(); }
    busy = true; pops(); $(".log").textContent = log;
    document.querySelectorAll(".panel button").forEach((b) => (b.disabled = true));
    setTimeout(() => {
      busy = false; tab = r.result.win ? "map" : "camp"; log = ""; draw(true);
      if (!r.result.win) sheet(`<div class="pic">${A.people.heroe}</div><h2>Vuelves al campamento</h2><p>${foe.name} pudo contigo esta vez. No pierdes nada de lo que has entrenado: cumple tus hábitos, sube de nivel y vuelve.</p>${back}`);
      else if (was.kind === "boss") sheet(`<div class="pic">${A.people.rey}</div><h2>El Rey despierta tarde</h2><p>${W.ending}</p><p class="need">Fin de la primera zona</p>${back}`);
      else sheet(`<div class="pic">${A.people.heroe}</div><h2>¡Victoria!</h2><p>${foe.name} se deshace en la Bruma. ${r.result.again ? (r.result.potion ? "Encuentras una poción." : "Ya no te caben más pociones.") : "El camino se abre."}</p>${back}`);
    }, 850);
  }
  function habit(id) {
    const h = W.habits.find((x) => x.id === id), before = R.level(S.xp[h.skill]).lvl, was = R.isDone(S, id, today());
    if (!save(R.toggleHabit(S, W, id, today()))) return toast("Ya usaste esa energía, así que se queda marcado.");
    const lvl = R.level(S.xp[h.skill]).lvl, name = W.skills[h.skill].name;
    draw();
    toast(was ? "Desmarcado." : lvl > before ? `¡${name} sube a nivel ${lvl}!` : `+1 ${name} y +1 energía`);
  }
  const does = {
    close: closeSheet,
    intro: () => { save({ ...S, seen: true }); closeSheet(); },
    flee: () => sheet(`<h2>¿Retirarte?</h2><p>Vuelves al mapa. La energía de este combate no se recupera.</p><button class="go" data-do="close">Seguir peleando</button><button class="plain" data-do="fled">Retirarme</button>`),
    fled: () => { closeSheet(); if (S.battle) save(R.flee(S)); log = ""; tab = "map"; draw(true); },
    reset: () => sheet(`<h2>¿Empezar de nuevo?</h2><p>Se borran tu héroe, tu mapa y tus hábitos marcados. No se puede deshacer.</p><button class="go" data-do="close">Conservar mi partida</button><button class="plain" data-do="wipe">Borrar y empezar de nuevo</button>`),
    wipe: () => { save({ ...R.fresh(), rev: S.rev }); log = ""; tab = "camp"; draw(true); intro(); },
  };
  function intro() { sheet(`<div class="pic">${A.people.linde}</div><h2>${W.title}</h2><p>${W.intro}</p><p>Marca los hábitos que cumplas: cada uno te hace más fuerte y te da energía para explorar. Te dejo 2 de energía para que mires el bosque hoy mismo.</p><button class="go" data-do="intro">Encender la brasa</button>`); }

  $("#app").addEventListener("click", (e) => {
    if (e.target.id === "sheet" && S.seen) return closeSheet();
    const b = e.target.closest("button"); if (!b || busy) return;
    const d = b.dataset;
    if (d.tab) { $("#toast").classList.remove("on"); closeSheet(); tab = d.tab; draw(true); }
    else if (d.habit) habit(d.habit);
    else if (d.node) openNode(d.node);
    else if (d.enter) enter(d.enter);
    else if (d.act) play(d.act);
    else if (d.do) does[d.do]();
  });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && S.seen) closeSheet(); });
  // Si la página quedó abierta de ayer, al volver se ve el día nuevo.
  let day = today();
  const newDay = () => { if (day !== today()) { day = today(); if (!busy) draw(); } };
  document.addEventListener("visibilitychange", newDay); setInterval(newDay, 30000);

  function start(kept) {
    S = R.hydrate([local(), kept?.S].filter(Boolean).sort((a, b) => (b.rev || 0) - (a.rev || 0))[0], W);
    if (["camp", "map", "hero"].includes(kept?.tab)) tab = kept.tab;
    draw(true);
    if (!S.seen) intro();
    connect();
  }
  const hot = window.claude?.hot;
  hot?.snapshot?.(() => ({ S, tab }));
  hot?.ready ? hot.ready(start) : start(hot?.data ?? {});
}
