// Small hash router. Content lives in boards.js, sensors.js and ideas.js.
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const REPO = 'https://github.com/balexandre/electronic-projects/tree/main/';
const TABS = [['boards', '🧠', 'Boards'], ['radio', '📡', 'Radio'], ['sensors', '🌡️', 'Sensors'], ['combine', '🧩', 'Combine'], ['hardware', '🔩', 'Case'], ['ideas', '🏡', 'Ideas']];
const LEVELS = ['', 'Super easy', 'Easy', 'Medium', 'Tricky', 'Expert'];
const BUS = { i2c: 'I²C (shared wires)', uart: 'UART (own two wires)', analog: 'Analog pin', digital: 'One digital pin', digital2: 'Two digital pins', onewire: '1-Wire (one shared pin)', ble: 'Bluetooth, no wires' };
const board = k => BOARDS.find(b => b.key === k);
const sensor = k => SENSORS.find(s => s.key === k);

const store = { get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} } };
let picked = store.get('learn-combine', ['ld2410c', 'bh1750']).filter(sensor);
let filter = 'all', place = 'All', pick = null;

const dots = n => `<span class="lvl"><span class="dots" aria-hidden="true">${'●'.repeat(n)}${'○'.repeat(5 - n)}</span> ${LEVELS[n]}</span>`;
const have = x => x.have ? '<span class="chip ok">✓ Have it</span>' : '';
const list = a => `<ul>${a.map(t => `<li>${esc(t)}</li>`).join('')}</ul>`;
const rowsTable = r => `<dl class="spec">${r.filter(x => x[1]).map(([k, v]) => `<div><dt>${k}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl>`;
const radioChips = b => [
  b.wifi ? `<span class="chip wifi">${b.wifi.replace(' · ', ' ')}</span>` : '<span class="chip no">No Wi-Fi</span>',
  b.bt ? `<span class="chip bt">Bluetooth ${b.bt}</span>` : '<span class="chip no">No Bluetooth</span>',
  b.mesh ? `<span class="chip mesh">${b.mesh}</span>` : ''].join('');
const goodBad = x => `<div class="gb"><div class="good"><b>👍 Good for</b>${esc(x.good)}</div><div class="bad"><b>👎 Watch out</b>${esc(x.bad)}</div></div>`;

const views = {
  boards() {
    const p = pick === null ? null : PICKS[pick];
    return `<h1>Boards</h1><p class="sub">Every ESP32 has a processor and pins. The letter tells you what it’s made for.</p>
    <div class="letters">${LETTERS.map(l => `<div><b>${l[0]}</b><span><strong>${l[1]}</strong>${l[2]}</span></div>`).join('')}</div>
    <p class="note">The words are a memory aid, not Espressif’s own names.</p>
    <h2>What are you building?</h2>
    <div class="pills">${PICKS.map((x, i) => `<button type="button" class="pill" data-pick="${i}" aria-pressed="${pick === i}">${esc(x.q)}</button>`).join('')}</div>
    <div aria-live="polite">${p ? `<a class="answer" href="#/boards/${p.a}" style="--c:${board(p.a).color}"><span class="emoji">${board(p.a).emoji}</span><span><b>${board(p.a).name}</b> ${have(board(p.a))}<br>${esc(p.why)}</span></a>` : ''}</div>
    <h2>Pick a board</h2>
    <div class="grid">${BOARDS.map(b => `<a class="card" href="#/boards/${b.key}" style="--c:${b.color}">
      <div class="head"><span class="emoji">${b.emoji}</span><div><h3>${b.name}</h3>${dots(b.level)}</div></div>
      <p>${esc(b.short)}</p><div class="chips">${have(b)}${radioChips(b)}</div></a>`).join('')}</div>
    <h2>Side by side</h2>
    <div class="scroll" tabindex="0" role="region" aria-label="Board comparison"><table><thead><tr><th>Board</th><th>Wi-Fi</th><th>Bluetooth</th><th>Zigbee / Thread</th><th>Processor</th><th>Memory</th><th>Pins</th><th>Chip in deep sleep</th><th>Extras</th></tr></thead><tbody>
    ${BOARDS.map(b => `<tr><th><a href="#/boards/${b.key}">${b.key}</a></th><td>${b.wifi || '<i>none</i>'}</td><td>${b.bt || '<i>none</i>'}</td><td>${b.mesh ? 'Yes' : '<i>no</i>'}</td><td>${b.cpu}</td><td>${b.ram}</td><td>${b.gpio}</td><td>${b.sleep}</td><td>${b.extras}</td></tr>`).join('')}</tbody></table></div>
    <p class="note">Deep sleep is for the bare chip. On a cheap board, the power light and voltage regulator often use far more, so a battery lasts much less than the number suggests. “—” means no figure noted yet.</p>
    <h2>Other names you’ll see</h2>
    <dl class="names">${OTHER_CHIPS.map(o => `<div><dt>${o[0]}</dt><dd>${o[1]}</dd></div>`).join('')}</dl>
    <h2>Chip, module or board?</h2>
    <p class="prose">Shops mix these up. The <b>chip</b> is the black square (ESP32-C3). A <b>module</b> is the chip under a metal lid with an antenna, made to be soldered to a circuit board (ESP32-C3-MINI-1). A <b>dev board</b> adds USB, a voltage regulator and pins (C3 Super Mini). For DIY, buy dev boards. “C3 Mini” can mean any of the three, so look at the photo.</p>`;
  },
  board(k) {
    const b = board(k); if (!b) return missing('boards');
    return `<a class="back" href="#/boards">← All boards</a>
    <div class="detail"><article class="sheet" style="--c:${b.color}"><header><span class="emoji">${b.emoji}</span><div><h1>${b.name}</h1>${b.have ? `✓ ${b.haveNote}` : 'Not bought yet'}</div></header>
      <div class="body"><p class="lead">${esc(b.short)}</p>
      <div class="tiles"><div><span>📶 Wi-Fi</span><b>${b.wifi ? b.wifi.split(' · ')[0] : 'None'}</b><small>${b.wifi ? b.wifi.split(' · ')[1] : ''}</small></div>
      <div><span>🔵 Bluetooth</span><b>${b.bt || 'None'}</b></div><div><span>🐝 Zigbee / Thread</span><b>${b.mesh ? 'Yes' : 'No'}</b></div><div><span>📌 Pins</span><b>${b.gpio.split(' ')[0]}</b><small>${b.gpio.includes('(') ? esc(b.gpio.slice(b.gpio.indexOf('(') + 1, -1)) : ''}</small></div></div>
      ${rowsTable([['Processor', b.cpu], ['Memory', b.ram], ['Chip in deep sleep', b.sleep], ['Extras', b.extras], ['Home Assistant', b.esphome], ['Boards to buy', b.buy]])}
      ${goodBad(b)}</div></article>
    <aside><h2>About the ${b.key}</h2><p>${esc(b.about)}</p><h3>Tips</h3>${list(b.tips)}
      ${b.used.length ? `<h3>Used in this repo</h3><ul>${b.used.map(u => `<li><a href="${REPO}${u[0]}">${u[1]}</a></li>`).join('')}</ul>` : ''}
      ${IDEAS.some(i => i.board === k) ? `<h3>Ideas for it</h3><ul>${IDEAS.filter(i => i.board === k).map(i => `<li><a href="#/ideas/${i.key}">${esc(i.name)}</a></li>`).join('')}</ul>` : ''}</aside></div>
    ${k === 'C3' ? `<h2>Size and pins: C3 Super Mini</h2><div class="split"><div>${figure('C3', CAPTIONS.C3)}${legend}</div><div>${sizes('C3')}${measureNote}</div></div>` : PINOUTS[k] ? `<h2>Pins: ${PINOUTS[k].name}</h2><div class="split"><figure>${pinout(k)}<figcaption>Seen from above. The numbers are GPIO numbers. Not to scale.</figcaption></figure><div>${legend}${PINOUTS[k].usb ? `<p>GPIO${PINOUTS[k].usb} are the chip’s USB data pins: leave them free if you use that port.</p>` : ''}<p>${PINOUTS[k].note || ''}</p><p class="note">From Espressif’s user guide for this board. Other makers’ boards put the pins elsewhere: follow the print on yours.</p></div></div>` : '<p class="note">No pinout here: this chip comes on very different boards. Use the maker’s own drawing.</p>'}`;
  },
  radio() {
    return `<h1>Radio</h1><p class="sub">How the board talks to Home Assistant. This decides the chip more than speed or memory does.</p>
    <div class="flow"><div><b>1</b>Is there a socket nearby? <strong>Wi-Fi</strong>, on a C3.</div><div><b>2</b>On a battery? <strong>Zigbee</strong>, on an H2.</div><div><b>3</b>Reading a ready-made battery tag? <strong>Bluetooth</strong>, with a C3 listening.</div></div>
    <div class="grid">${RADIOS.map(r => `<article class="card flat" style="--c:${r.color}"><div class="head"><span class="emoji">${r.emoji}</span><div><h3>${r.name}</h3><span class="lvl">${r.chips}</span></div></div>
    <p>${esc(r.short)}</p>${rowsTable([['Use it for', r.use], ['Not for', r.avoid], ['You need', r.needs]])}</article>`).join('')}</div>`;
  },
  sensors() {
    const f = s => filter === 'all' || (filter === 'have' ? s.have : s.group === filter);
    return `<h1>Sensors</h1><p class="sub">All of these work with ESPHome, so Home Assistant finds them by itself.</p>
    <div class="pills">${[['all', 'All', ''], ['have', 'Have it', '✓'], ...GROUPS].map(g => `<button type="button" class="pill" data-filter="${g[0]}" aria-pressed="${filter === g[0]}">${g[2]} ${g[1]}</button>`).join('')}</div>
    <div class="grid">${SENSORS.filter(f).map(s => `<a class="card" href="#/sensors/${s.key}" style="--c:${s.color}"><div class="head"><span class="emoji">${s.emoji}</span><div><h3>${s.name}</h3><span class="lvl">${s.what}</span></div></div>
    <p>${esc(s.short)}</p><div class="chips">${have(s)}<span class="chip">${BUS[s.bus].split(' (')[0].split(',')[0]}</span>${s.volt.startsWith('5') ? '<span class="chip warn">5 V</span>' : ''}${s.power === 'battery' ? '<span class="chip">🔋 Battery friendly</span>' : ''}</div></a>`).join('')}</div>`;
  },
  sensor(k) {
    const s = sensor(k); if (!s) return missing('sensors');
    const c = combine([k]), ideas = IDEAS.filter(i => i.parts.includes(k)), on = picked.includes(k);
    const yaml = c.yaml.slice(c.yaml.indexOf('\n', c.yaml.indexOf('output_power')) + 2);
    return `<a class="back" href="#/sensors">← All sensors</a>
    <div class="detail"><article class="sheet" style="--c:${s.color}"><header><span class="emoji">${s.emoji}</span><div><h1>${s.name}</h1>${s.what}${s.have ? ' · ✓ Have it' : ''}</div></header>
      <div class="body"><p class="lead">${esc(s.short)}</p>
      ${rowsTable([['Connects by', BUS[s.bus]], ['Address', s.addr && s.addr + (s.alt ? ` (or ${s.alt})` : '')], ['Power', s.volt], ['Runs on', s.bus === 'ble' ? 'Its own coin cell' : s.power === 'mains' ? 'USB power' : 'USB or battery'], ['Signal', s.signal], ['Two on one board?', s.two]])}
      ${goodBad(s)}
      ${c.rows.length ? `<h2>Wiring to a C3 Super Mini</h2>${wires(c.rows)}` : ''}</div></article>
    <aside><h2>About it</h2><p>${esc(s.about)}</p><h3>Compared with others</h3><p>${esc(s.vs)}</p><h3>Tips</h3>${list(s.tips)}
      <h3>Goes well with</h3><ul>${s.pairs.map(p => `<li><a href="#/sensors/${p[0]}">${sensor(p[0]).name}</a>: ${esc(p[1])}</li>`).join('')}</ul>
      <button type="button" class="btn" data-add="${k}">${on ? '✓ In Combine. Open it' : '🧩 Add to Combine'}</button>
      ${ideas.length ? `<h3>Ideas with it</h3><ul>${ideas.map(i => `<li><a href="#/ideas/${i.key}">${esc(i.name)}</a></li>`).join('')}</ul>` : ''}</aside></div>
    ${DRAWINGS[k] ? `<h2>Size and pins</h2><div class="split">${figure(k, CAPTIONS[k])}<div>${sizes(k)}${measureNote}</div></div>` : ''}
    <h2>ESPHome config</h2><p class="note">Only the part for this sensor, with the pins from the wiring table. Combine writes the whole file.</p>${code(yaml)}`;
  },
  combine() {
    const c = combine(picked);
    return `<h1>Combine</h1><p class="sub">Choose the sensors for one box. You get the pins on a C3 Super Mini, a check that they fit together, and the ESPHome file.</p>
    ${GROUPS.map(g => `<fieldset><legend>${g[2]} ${g[1]}</legend><div class="pills">${SENSORS.filter(s => s.group === g[0]).map(s => `<button type="button" class="pill" data-toggle="${s.key}" aria-pressed="${picked.includes(s.key)}">${s.name}${s.have ? ' <span class="tick" title="Have it">✓</span>' : ''}</button>`).join('')}</div></fieldset>`).join('')}
    <p class="note">✓ marks what you already have.</p>
    ${!c.list.length ? '<p class="empty">Tap a sensor above to start. LD2410C with BH1750 is a good first pair.</p>' : `
    <div aria-live="polite">${c.problems.map(p => `<p class="msg stop">⛔ ${esc(p)}</p>`).join('') || '<p class="msg fine">✅ These fit together on one C3 Super Mini.</p>'}</div>
    ${list(c.notes)}
    ${c.rows.length ? `<h2>Wiring</h2>${wires(c.rows, true)}` : ''}
    ${c.yaml ? `<h2>ESPHome config</h2><p class="note">Passwords and the key go in secrets.yaml. Where a comment says “measure yours”, put in your own numbers.</p>${code(c.yaml)}` : ''}`}`;
  },
  hardware() {
    return `<h1>Case parts</h1><p class="sub">What you have for building printed cases, with the sizes to design around.</p>
    ${HARDWARE.map(h => `<section class="hw" style="--c:${h.color}"><div class="head"><span class="emoji">${h.emoji}</span><div><h2>${h.name}</h2><span class="lvl">${h.what}</span> <span class="chip ok">✓ ${h.haveNote || 'Have it'}</span></div></div><p>${esc(h.short)}</p>
      ${DRAWINGS[h.key] ? `<div class="split">${figure(h.key)}<div>${sizes(h.key)}</div></div>` : ''}${list(h.tips)}</section>`).join('')}
    <h2>Boards and sensors with drawings</h2><ul><li><a href="#/boards/C3">ESP32-C3 Super Mini</a></li>${SENSORS.filter(x => DRAWINGS[x.key]).map(x => `<li><a href="#/sensors/${x.key}">${x.name}</a></li>`).join('')}</ul>
    <h2>Rules of thumb for a sensor case</h2>${list(['Add 0.2 mm on each side around a circuit board.', 'Keep the ESP32’s antenna end free of metal, wires and magnets.', 'Give a temperature sensor its own vented corner, below the ESP32 if the case hangs on a wall. Warm air rises.', 'Radar sees through 1–2 mm of plastic. Light sensors need a real window.', 'Keep the ESP32’s own USB port reachable for the first flash.'])}`;
  },
  ideas() {
    const places = ['All', ...new Set(IDEAS.map(i => i.place))];
    const count = SENSORS.filter(s => !s.have).map(s => [s, IDEAS.filter(i => i.parts.includes(s.key))]).filter(x => x[1].length > 1).sort((a, b) => b[1].length - a[1].length).slice(0, 5);
    return `<h1>Ideas</h1><p class="sub">Things worth building at home, starting from the boards and sensors you already have.</p>
    <div class="pills">${places.map(p => `<button type="button" class="pill" data-place="${p}" aria-pressed="${place === p}">${p}</button>`).join('')}</div>
    <div class="grid">${IDEAS.filter(i => place === 'All' || i.place === place).map(i => { const miss = missingParts(i); return `<a class="card" href="#/ideas/${i.key}" style="--c:${board(i.board).color}"><div class="head"><span class="emoji">${i.emoji}</span><div><h3>${esc(i.name)}</h3>${dots(i.level)}</div></div>
    <p>${esc(i.what)}</p><div class="chips">${miss.length ? `<span class="chip">To buy: ${miss.join(', ')}</span>` : '<span class="chip ok">✓ You have the parts</span>'}</div></a>`; }).join('')}</div>
    <h2>What to order next</h2><p class="prose">The sensors that open up the most ideas on this page:</p>
    <ol class="buy">${count.map(([s, i]) => `<li><a href="#/sensors/${s.key}">${s.name}</a> <span>${s.what} · used in ${i.length} ideas</span></li>`).join('')}</ol>
    <h2 id="tomato">Numbers for tomatoes</h2>${tomato()}`;
  },
  idea(k) {
    const i = IDEAS.find(x => x.key === k); if (!i) return missing('ideas');
    const b = board(i.board), miss = missingParts(i);
    return `<a class="back" href="#/ideas">← All ideas</a><div class="one"><h1>${i.emoji} ${esc(i.name)}</h1><p class="sub">${i.place} · ${LEVELS[i.level]}</p>
    <p class="lead">${esc(i.what)}</p><h2>How</h2><p>${esc(i.how)}</p>
    <h2>Parts</h2><ul class="parts"><li><a href="#/boards/${b.key}">${b.name}</a> ${have(b)}</li>${i.parts.map(p => `<li><a href="#/sensors/${p}">${sensor(p).name}</a> <span>${sensor(p).what}</span> ${have(sensor(p))}</li>`).join('')}${i.extra ? `<li>${esc(i.extra)}</li>` : ''}</ul>
    <p>${miss.length ? `Still to buy: ${miss.join(', ')}.` : 'You have everything apart from wire and a case.'}</p>
    ${i.board === 'C3' ? `<button type="button" class="btn" data-set="${i.parts.join(',')}">🧩 Wiring and config</button>` : '<p class="note">Combine writes configs for the C3. This one is for an H2, which uses other pins and Zigbee instead of Wi-Fi.</p>'}
    ${i.repo ? `<p><a href="${REPO}${i.repo}">Open the project in the repo</a></p>` : ''}
    <h2>Or buy it?</h2><p>${esc(i.buyInstead)}</p></div>${['tomatoes', 'watering'].includes(k) ? `<h2>Numbers to aim for</h2>${tomato()}` : ''}`;
  },
};

const legend = '<p class="legend"><span class="tag v5">5 V</span><span class="tag v3">3.3 V</span><span class="tag gnd">Ground</span><span class="tag io">Free to use</span><span class="tag ana">Also analog</span><span class="tag care">Read at boot, avoid</span><span class="tag nc">Not for sensors</span></p>';
const sizes = k => !SIZES[k] ? '' : `<div class="scroll" tabindex="0" role="region" aria-label="Sizes"><table class="sizes"><thead><tr><th>Size</th><th>Value</th><th>CAD name</th><th>From</th></tr></thead><tbody>${SIZES[k].map(r => `<tr><td>${r[0]}</td><td><b>${r[1]}</b></td><td><code>${r[2]}</code></td><td>${r[3]}</td></tr>`).join('')}</tbody></table></div>`;
const figure = (k, cap) => DRAWINGS[k] ? `<figure>${DRAWINGS[k]()}<figcaption>${cap || ''} All sizes in mm.</figcaption></figure>` : '';
const CAPTIONS = {
  C3: 'Seen from above, USB-C at the top. The numbers are GPIO numbers. From below, left and right swap.',
  ld2410c: 'Pin order along the header: 1 TX, 2 RX, 3 OUT, 4 GND, 5 VCC. Check the board’s print for which end is 1. The header’s exact place along the edge is approximate.',
  as5600: 'The magnet spins over the centre of the chip. OUT and GPO stay unconnected.',
  bh1750: 'Pin order worked out from the traces in the picture, seen from the chip side. Check it against the names on the back.',
};
const measureNote = '<p class="note">“Photo” values are scaled from a picture, about ±0.5 mm. Print a small fit test before a tight case. The same list, for CAD, is in boards.md.</p>';
const missing = r => `<p class="empty">That page doesn’t exist. <a href="#/${r}">Go back to the list</a>.</p>`;
const missingParts = i => [...(board(i.board).have ? [] : [board(i.board).name]), ...i.parts.map(sensor).filter(s => !s.have).map(s => s.name), ...(i.extra ? [i.extra] : [])];
const tomato = () => `<dl class="names">${TOMATO.map(t => `<div><dt>${t[0]} ${t[1]}<b>${t[2]}</b></dt><dd>${t[3]}.</dd></div>`).join('')}</dl><p class="note">Starting points. Temperatures from the University of Arizona’s greenhouse tomato guide; VPD from Michigan State University Extension.</p>`;
const wires = (rows, named) => `<div class="scroll" tabindex="0" role="region" aria-label="Wiring"><table class="wires"><thead><tr>${named ? '<th>Sensor</th>' : ''}<th>Sensor pin</th><th>C3 pin</th></tr></thead><tbody>${rows.map((r, n) => `<tr${named && n && rows[n - 1].sensor !== r.sensor ? ' class="new"' : ''}>${named ? `<td>${!n || rows[n - 1].sensor !== r.sensor ? r.sensor.name : ''}</td>` : ''}<td>${esc(r.from)}</td><td><code class="${r.to === '5V' ? 'v5' : r.to === '3V3' ? 'v3' : r.to === 'GND' ? 'gnd' : ''}">${esc(r.to)}</code></td></tr>`).join('')}</tbody></table></div>`;
const code = t => `<div class="code"><button type="button" class="copy" data-copy>Copy</button><pre tabindex="0"><code>${esc(t.trim())}</code></pre></div>`;

function render(keep) {
  const [, r = 'boards', k] = location.hash.split('/');
  const one = { boards: 'board', sensors: 'sensor', ideas: 'idea' }[r];
  $('#app').innerHTML = k && one ? views[one](decodeURIComponent(k)) : (TABS.some(t => t[0] === r) ? views[r]() : views.boards());
  $('#tabs').innerHTML = TABS.map(t => `<a href="#/${t[0]}"${t[0] === (TABS.some(x => x[0] === r) ? r : 'boards') ? ' aria-current="page"' : ''}><span aria-hidden="true">${t[1]}</span>${t[2]}</a>`).join('');
  const h = $('#app h1'); document.title = (h ? h.textContent.trim() + ' · ' : '') + 'Electronics Learn';
  if (!keep) scrollTo(0, 0);
}

$('#app').addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  const d = b.dataset, save = () => store.set('learn-combine', picked);
  let again;
  if (d.pick) { pick = pick === +d.pick ? null : +d.pick; again = `[data-pick="${d.pick}"]`; }
  else if (d.filter) { filter = d.filter; again = `[data-filter="${d.filter}"]`; }
  else if (d.place) { place = d.place; again = `[data-place="${d.place}"]`; }
  else if (d.toggle) { picked = picked.includes(d.toggle) ? picked.filter(x => x !== d.toggle) : [...picked, d.toggle]; save(); again = `[data-toggle="${d.toggle}"]`; }
  else if (d.add) { if (!picked.includes(d.add)) picked.push(d.add); save(); location.hash = '#/combine'; return; }
  else if (d.set) { picked = d.set.split(','); save(); location.hash = '#/combine'; return; }
  else if ('copy' in d) {
    const text = b.parentNode.querySelector('code').textContent, say = t => { b.textContent = t; setTimeout(() => { b.textContent = 'Copy'; }, 1500); };
    (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject()).then(() => say('Copied'), () => { getSelection().selectAllChildren(b.parentNode.querySelector('code')); say('Press Ctrl+C'); });
    return;
  }
  if (again) { render(true); $(again).focus({ preventScroll: true }); }
});
// Theme: system (follows the device, the default) → light → dark. Same order and icons as Filament Stock.
const THEMES = {
  system: ['System', '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>'],
  light: ['Light', '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'],
  dark: ['Dark', '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>'],
};
const nextTheme = t => { const k = Object.keys(THEMES); return k[(k.indexOf(t) + 1) % k.length]; };
function showTheme(t) {
  const root = document.documentElement, btn = $('#theme'), next = THEMES[nextTheme(t)][0];
  if (t === 'system') delete root.dataset.theme; else root.dataset.theme = t;   // the CSS follows the device when it's unset
  btn.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true">${THEMES[t][1]}</svg>`;
  btn.title = `Theme: ${THEMES[t][0]} (click for ${next})`;
  btn.setAttribute('aria-label', `Theme: ${THEMES[t][0]}. Switch to ${next}`);
}
$('#theme').addEventListener('click', () => {
  const t = nextTheme(document.documentElement.dataset.theme || 'system');
  showTheme(t);
  try { localStorage.setItem('learn-theme', t); } catch {}
});
showTheme(document.documentElement.dataset.theme || 'system');
addEventListener('hashchange', () => render());
render();
