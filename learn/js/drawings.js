// Size drawings and pinouts, drawn as SVG in millimetres (1 unit = 1 mm) from the sellers' measured pictures.
// SIZES holds the same values as ../boards.md, with its CAD parameter names. Change both together.
// "photo" = scaled from a picture, about ±0.5 mm. Measure before you print something tight.
const SIZES = {
  C3: [['Board', '18.00 × 22.52 mm', 'esp_w, esp_h', 'drawing'], ['Pin rows, centre to centre', '15.24 mm', '—', 'drawing'], ['Pin spacing', '2.54 mm, 8 each side', '—', 'standard'],
    ['USB-C sticks out', '1.4–1.9 mm', 'usbr_out', 'photo'], ['USB-C shell', 'about 9.0 × 3.3 mm', 'usbr_w, usbr_h', 'typical'], ['Board thickness', '1.0 mm', 'esp_t', 'estimate'], ['First pin to USB edge', '1.6 mm', '—', 'photo']],
  ld2410c: [['Board', '16 × 22 mm', 'rad_w, rad_h', 'drawing'], ['Height with header pins', '11 mm', 'rad_z', 'drawing'], ['Board thickness', '1 mm', 'rad_t', 'drawing'], ['Header', '5 pins, 2.54 mm, along the 22 mm side', '—', 'drawing']],
  as5600: [['Board', '23 × 23 mm', 'mag_enc_w', 'drawing'], ['Hole spacing', '17 × 17 mm', 'mag_enc_sp', 'drawing'], ['Hole to edge', '3 mm', '—', 'from the two above'], ['Hole diameter', 'about 3.5–4 mm', 'mag_enc_d', 'photo'], ['Chip', 'in the centre of the board', '—', 'photo']],
  bh1750: [['Board', '13.9 × 18.5 mm', 'lux_w, lux_h', 'drawing'], ['Light chip', 'centred, 7.1 mm from the hole end', 'lux_chip_y', 'photo'], ['Mounting holes', 'Ø about 3.2 mm, 9 mm apart, 2.5 mm from the end', 'lux_hole_sp', 'photo'], ['Pins', '5, 2.54 mm', '—', 'standard']],
  usbc: [['Front plate', '15.5 × 9 mm', 'usb_fl_w, usb_fl_h', 'drawing'], ['Total depth', '11 mm', 'usb_z', 'drawing'], ['Wires', '105 mm', '—', 'drawing'], ['Hole to cut', '12.4 × 6.4 mm', 'usb_w, usb_d', 'fit test, to confirm']],
  magnet: [['Magnet', 'Ø 8 × 3 mm', '—', 'seller'], ['Pocket', 'Ø 8.3 mm', 'mag_d', 'presence-sensor case'], ['Pocket depth', '3.0 mm or more', '—', 'presence-sensor case']],
};

const D = {
  text: (x, y, t, o = '') => `<text x="${x}" y="${y}" ${o}>${t}</text>`,
  // horizontal and vertical dimension lines
  h: (a, b, y, t, from) => `<g class="dim"><path d="M${a} ${from}V${y - .6 * Math.sign(from - y)}M${b} ${from}V${y - .6 * Math.sign(from - y)}"/><path marker-start="url(#ar)" marker-end="url(#ar)" d="M${a} ${y}H${b}"/>${D.text((a + b) / 2, y - .5, t)}</g>`,
  v: (a, b, x, t, from) => `<g class="dim"><path d="M${from} ${a}H${x + .6 * Math.sign(x - from)}M${from} ${b}H${x + .6 * Math.sign(x - from)}"/><path marker-start="url(#ar)" marker-end="url(#ar)" d="M${x} ${a}V${b}"/><text transform="translate(${x - .5} ${(a + b) / 2}) rotate(-90)">${t}</text></g>`,
  svg: (x, y, w, h, label, body) => `<svg class="draw" viewBox="${x} ${y} ${w} ${h}" role="img" aria-label="${label}"><defs><marker id="ar" viewBox="0 0 6 6" refX="6" refY="3" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 .5L6 3L0 5.5z"/></marker></defs>${body}</svg>`,
  pad: (x, y) => `<circle class="pad" cx="${x}" cy="${y}" r=".75"/>`,
  tag: (x, y, t, c, right) => `<g class="tag ${c}"><rect x="${right ? x : x - 4.6}" y="${y - .95}" width="4.6" height="1.9" rx=".5"/>${D.text(right ? x + 2.3 : x - 2.3, y + .5, t)}</g>`,
};
const role = (p, b) => /^(5V|VCC|VBAT)$/.test(p) ? 'v5' : /^3(V3|\.3)$/.test(p) ? 'v3' : /^(G|GND)$/.test(p) ? 'gnd' : /^(NC|RST|EN)$/.test(p) ? 'nc' : (b.avoid || []).includes(p) ? 'nc' : (b.care || []).includes(p) ? 'care' : (b.analog || []).includes(p) ? 'ana' : 'io';

const DRAWINGS = {
  C3() {
    const L = ['5', '6', '7', '8', '9', '10', '20', '21'], R = ['5V', 'G', '3.3', '4', '3', '2', '1', '0'], b = PINOUTS.C3, y = i => 1.6 + 2.54 * i;
    return D.svg(-9, -8, 39, 33.5, 'C3 Super Mini seen from above: 18 by 22.52 mm, pin rows 15.24 mm apart',
      `<rect class="pcb" width="18" height="22.52" rx=".4"/><rect class="metal" x="4.5" y="-1.7" width="9" height="7.3" rx=".8"/>${D.text(9, 2.4, 'USB-C', 'class="dark"')}
      <rect class="part" x="4.2" y="7.4" width="3.9" height="3"/><rect class="part" x="9.7" y="7.4" width="3.9" height="3"/>${D.text(6.15, 9.3, 'BOOT', 'class="dark s"')}${D.text(11.65, 9.3, 'RST', 'class="dark s"')}
      <rect class="chip-b" x="7" y="12.2" width="4.6" height="4.6" transform="rotate(45 9.3 14.5)"/><rect class="ant" x="5.4" y="20.1" width="7.1" height="2.2"/>${D.text(9, 21.7, 'antenna', 'class="dark s"')}
      ${L.map((p, i) => D.pad(1.38, y(i)) + D.tag(-.4, y(i), p, role(p, b))).join('')}${R.map((p, i) => D.pad(16.62, y(i)) + D.tag(18.4, y(i), p, role(p, b), true)).join('')}
      ${D.h(0, 18, -5.6, '18.00', 0)}${D.h(1.38, 16.62, -2.9, '15.24', 1)}${D.v(0, 22.52, 26.5, '22.52', 23.4)}`);
  },
  ld2410c() {
    return D.svg(-3, -4, 40, 23, 'LD2410C: 22 by 16 mm, 11 mm high with its header',
      `<rect class="pcb blue" width="22" height="16" rx="1.4"/><rect class="chip-b" x="5.6" y="1" width="12.7" height="2.54"/>${[0, 1, 2, 3, 4].map(i => D.pad(6.87 + 2.54 * i, 2.27)).join('')}
      ${D.text(11, 8.6, 'parts side', 'class="light"')}${D.text(11, 11, 'the radar looks out of the back', 'class="light s"')}
      ${D.h(0, 22, -1.8, '22', 0)}${D.v(0, 16, -1, '16', 0)}
      <g transform="translate(27 0)"><rect class="pcb blue" width="1" height="16"/><rect class="chip-b" x="1" y="1" width="2.5" height="2.54"/><rect class="metal" x="3.5" y="2" width="6.5" height=".6"/>${D.h(0, 10, 7, '11', 3)}${D.text(5, 12, 'side view', 'class="lbl"')}</g>`);
  },
  as5600() {
    const T = ['DIR', 'SCL', 'SDA', 'GPO'], B = ['VCC', 'OUT', 'GND'];
    return D.svg(-6, -7.5, 41, 37, 'AS5600 board: 23 by 23 mm with four holes 17 mm apart',
      `<rect class="pcb pale" width="23" height="23" rx="2.5"/>${[[3, 3], [20, 3], [3, 20], [20, 20]].map(h => `<circle class="hole" cx="${h[0]}" cy="${h[1]}" r="1.85"/>`).join('')}
      <rect class="chip-b" x="9" y="9.6" width="5" height="3.9"/><path class="cross" d="M11.5 7.6v7.9M7 11.5h9"/>${D.text(17.7, 9.6, 'magnet', 'class="dark s"')}${D.text(17.7, 11, 'over this', 'class="dark s"')}
      ${T.map((p, i) => D.pad(7.7 + 2.54 * i, 4.6) + D.text(7.7 + 2.54 * i, 7, p, 'class="dark s"')).join('')}${B.map((p, i) => D.pad(8.7 + 2.54 * i, 18.5) + D.text(8.7 + 2.54 * i, 17, p, 'class="dark s"')).join('')}
      ${D.h(0, 23, -4.8, '23', 0)}${D.h(3, 20, -2, '17', 2)}${D.v(0, 23, 29.5, '23', 23)}${D.v(3, 20, 26.5, '17', 21)}`);
  },
  bh1750() {
    const P = ['ADDR', 'SDA', 'SCL', 'GND', 'VCC'];
    return D.svg(-6, -5.5, 32, 29, 'GY-302 board: 13.9 by 18.5 mm, light chip 7.1 mm from the hole end',
      `<rect class="pcb blue" width="13.9" height="18.5"/><circle class="hole" cx="2.45" cy="2.5" r="1.6"/><circle class="hole" cx="11.45" cy="2.5" r="1.6"/><rect class="chip-b" x="5.4" y="6.3" width="3.1" height="1.6"/><path class="cross" d="M6.95 4.8v4.6M3.6 7.1h6.7"/>
      ${D.text(6.95, 11, 'light chip', 'class="light s"')}${P.map((p, i) => D.pad(1.87 + 2.54 * i, 16.9) + `<text class="light s" transform="translate(${2.2 + 2.54 * i} 15.6) rotate(-90)" style="text-anchor:start">${p}</text>`).join('')}
      ${D.h(0, 13.9, -2, '13.9', 0)}${D.v(0, 18.5, 21, '18.5', 13.9)}${D.v(0, 7.1, 17.2, '7.1', 8.8)}`);
  },
  usbc() {
    return D.svg(-5, -4.5, 50, 24, 'USB-C panel socket: front plate 15.5 by 9 mm, 11 mm deep, hole to cut 12.4 by 6.4 mm',
      `<rect class="chip-b" width="15.5" height="9" rx="4.5"/><rect class="metal" x="3.4" y="2.9" width="8.7" height="3.2" rx="1.6"/>${D.h(0, 15.5, -1.8, '15.5', 1)}${D.v(0, 9, -1.4, '9', 1)}${D.text(7.75, 12, 'front', 'class="lbl"')}
      <g transform="translate(21 0)"><rect class="chip-b" y="0" width="1.6" height="9" rx=".5"/><rect class="chip-b" x="1.6" y="1.3" width="9.4" height="6.4"/><path class="w-red" d="M11 3.2h9"/><path class="w-blk" d="M11 5.8h9"/>${D.h(0, 11, -1.8, '11', 1)}${D.text(16, 2.5, '+5 V', 'class="lbl"')}${D.text(16, 8, 'GND', 'class="lbl"')}${D.text(5.5, 12, 'side', 'class="lbl"')}</g>
      <rect class="cut" x="1.5" y="12.9" width="12.4" height="6.2" rx="1"/>${D.text(28, 16.6, '← hole to cut in the case: 12.4 × 6.4', 'class="lbl"')}`);
  },
  magnet() {
    return D.svg(-4, -4.5, 36, 16, 'Magnet: 8 mm across, 3 mm thick; pocket 8.3 mm',
      `<circle class="metal" cx="4" cy="4" r="4"/>${D.h(0, 8, -1.8, 'Ø 8', 4)}<g transform="translate(14 0)"><path class="case" d="M0 3H3V6.2H11.3V3H14.3V8.2H0z"/><rect class="metal" x="3.15" y="3" width="8" height="3"/>${D.h(3, 11.3, 1, 'Ø 8.3', 3)}${D.text(7.15, 10.3, 'pocket in the print', 'class="lbl"')}</g>`);
  },
};

// Pin tables. l and r run from top to bottom, seen from above. Official boards: Espressif's esp-dev-kits user guides.
// care = read at boot, avoid if you can · analog = can read analog · avoid = used by the flash or PSRAM
const w = s => s.split(' ');
const PINOUTS = {
  C3: { care: w('2 8 9'), analog: w('0 1 3 4') },
  C6: { name: 'ESP32-C6-DevKitC-1', note: 'Waveshare’s C6 board should follow the same layout, but that isn’t checked. Compare with the print on yours before wiring.',
    l: w('3V3 RST 4 5 6 7 0 1 8 10 11 2 3 5V G NC'), r: w('G TX RX 15 23 22 21 20 19 18 9 G 13 12 G NC'), care: w('4 5 8 9 15'), analog: w('0 1 2 3 6'), usb: '12 and 13' },
  H2: { name: 'ESP32-H2-DevKitM-1', l: w('3V3 RST 0 1 2 3 13 14 4 5 NC VBAT G 5V G'), r: w('G TX RX 10 11 25 12 8 22 G 9 G 27 26 G'), care: w('8 9 25'), analog: w('1 2 3 4 5'), usb: '26 and 27' },
  S3: { name: 'ESP32-S3-DevKitC-1', note: 'Your Waveshare round display is a different S3 board: most of its pins drive the screen.',
    l: w('3V3 3V3 RST 4 5 6 7 15 16 17 18 8 3 46 9 10 11 12 13 14 5V G'), r: w('G TX RX 1 2 42 41 40 39 38 37 36 35 0 45 48 47 21 20 19 G G'), care: w('0 3 45 46'), analog: w('1 2 4 5 6 7 8 9 10'), avoid: w('35 36 37'), usb: '19 and 20' },
  ESP32: { name: 'ESP32-DevKitC V4 (38 pins)', note: 'The 30-pin DevKit V1 has fewer pins in a different order.',
    l: w('3V3 EN 36 39 34 35 32 33 25 26 27 14 12 GND 13 D2 D3 CMD 5V'), r: w('GND 23 22 TX RX 21 GND 19 18 5 17 16 4 0 2 15 D1 D0 CLK'), care: w('0 2 5 12 15'), analog: w('32 33 34 35 36 39'), avoid: w('D0 D1 D2 D3 CMD CLK') },
  C5: { name: 'ESP32-C5-DevKitC-1 (v1.2)', l: w('3V3 RST 2 3 0 1 6 7 8 9 10 26 25 5V G NC'), r: w('G TX RX 24 23 NC/15 27 4 5 NC 28 G 14 13 G NC'), care: w('2 3 7 25 26 27 28'), analog: w('1 4 5 6'), usb: '13 and 14' },
};
function pinout(k) {
  const b = PINOUTS[k]; if (!b || !b.l) return '';
  const H = b.l.length * 2.54 + 11, y = i => 7.5 + 2.54 * i;
  return D.svg(-7, -1, 39.4, H + 3, `Pins of the ${b.name}, seen from above`, `<rect class="pcb" width="25.4" height="${H}" rx=".6"/><rect class="metal" x="4.2" y="1" width="17" height="19" rx=".5"/>${D.text(12.7, 4, 'antenna', 'class="dark"')}${D.text(12.7, 11, 'ESP32-' + (k === 'ESP32' ? 'WROOM' : k), 'class="dark"')}<rect class="metal" x="8.2" y="${H - 5}" width="9" height="6" rx=".8"/>${D.text(12.7, H - 1.6, 'USB', 'class="dark"')}
    ${b.l.map((p, i) => D.pad(1.3, y(i)) + D.tag(-.5, y(i), p, role(p, b))).join('')}${b.r.map((p, i) => D.pad(24.1, y(i)) + D.tag(25.9, y(i), p, role(p, b), true)).join('')}`);
}

const HARDWARE = [
  { key: 'usbc', name: 'USB-C socket, 2 wires', emoji: '🔌', color: '#dc2626', have: true, what: 'Power into a printed case',
    short: 'Clicks into a hole in the case. Red is +5 V, black is ground.',
    tips: ['Power only, no data: flash the ESP32 over its own USB first, or update over Wi-Fi.', 'Solder red to 5V and black to G. Never to 3V3.', 'Don’t power the board from this socket and its own USB at once.', 'Leave about 11 mm behind the wall, plus room to bend the wires.', 'Try a USB-C to USB-C charger. If nothing happens, the socket lacks the small resistors those chargers look for: use a USB-A to C cable.', 'Print usb-fit-test.stl in presence-sensors first.'] },
  { key: 'magnet', name: 'Magnets N52 8 × 3 mm', emoji: '🧲', color: '#64748b', have: true, haveNote: '80 bought', what: 'Lids and wall mounts',
    short: 'Strong little discs for lids and for hanging a case on a plate.',
    tips: ['Mark which side faces out before gluing. Two that push apart is the classic mistake.', 'Super glue holds them; so does pausing the print and closing plastic over them.', 'N52 magnets lose strength above about 80 °C: glue them in after printing, or let the bed cool.', 'Keep them out of the LD2410C’s view and away from the ESP32’s antenna.', 'They don’t work for the AS5600, which needs a magnet magnetised across. Keep them a few centimetres away from it too.', 'Keep loose ones away from small children: swallowing two is dangerous.'] },
  { key: 'insert', name: 'Brass inserts M2 (ruthex RX-M2x4)', emoji: '🔩', color: '#ca8a04', have: true, haveNote: '70 bought', what: 'Screw threads in plastic',
    short: 'Pressed into a printed hole with a soldering iron, so a lid can be screwed on many times.',
    tips: ['Print a test block with holes of 3.0, 3.2 and 3.4 mm and keep the one that holds best.', 'Make the hole at least 1 mm deeper than the insert (4 mm).', 'You still need M2 screws.'] },
  { key: 'mx125', name: 'MX1.25 plugs, 2 pins', emoji: '🪫', color: '#2563eb', have: true, haveNote: '20 sets', what: 'Battery leads',
    short: 'Small plug and socket pairs for batteries.',
    tips: ['Check + and − with a multimeter every time. The wire colours are often swapped.'] },
];
