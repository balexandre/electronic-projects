// Combine: gives every chosen sensor its pins on a C3 Super Mini, finds problems and writes the ESPHome config.
// No DOM in here, so tools/check-yaml.sh can run it in Node.
const C3 = {
  sda: 'GPIO6', scl: 'GPIO7',                              // same pins as presence-sensors
  uarts: [['GPIO20', 'GPIO21'], ['GPIO5', 'GPIO10']],      // [rx, tx]; logs go over USB, so both UARTs are free
  analog: ['GPIO0', 'GPIO1', 'GPIO3', 'GPIO4'],            // GPIO2 is a boot pin
  digital: ['GPIO10', 'GPIO5', 'GPIO4', 'GPIO3', 'GPIO1', 'GPIO0'],
};

function combine(keys) {
  const list = SENSORS.filter(s => keys.includes(s.key));
  const used = new Set(), rows = [], problems = [], left = [];
  const take = pool => { const p = pool.find(x => !used.has(x)); if (p) used.add(p); return p; };
  const isI2c = s => s.bus === 'i2c';
  const pins = {};

  list.filter(s => s.bus === 'uart').forEach((s, i) => {
    const u = C3.uarts[i];
    if (!u) return left.push(s);
    used.add(u[0]); used.add(u[1]);
    pins[s.key] = { rx: u[0], tx: u[1], uart: 'uart_' + s.key };
  });
  if (left.length) problems.push(`A C3 has two UARTs, so ${left.map(s => s.name).join(' and ')} won’t fit. Use a second C3, or an S3, which has three.`);

  const place = (s, pool, n) => {
    const got = Array.from({ length: n }, () => take(pool));
    if (got.some(p => !p)) { left.push(s); problems.push(`No free pin left for ${s.name}. Use a second C3 or a bigger board (C6 or S3).`); return; }
    pins[s.key] = { pin: got[0], pin2: got[1] };
  };
  list.filter(s => s.bus === 'analog').forEach(s => place(s, C3.analog, 1));
  list.filter(s => s.bus === 'onewire' || s.bus === 'digital').forEach(s => place(s, C3.digital, 1));
  list.filter(s => s.bus === 'digital2').forEach(s => place(s, C3.digital, 2));

  const seen = {};
  list.filter(isI2c).forEach(s => {
    if (seen[s.addr]) { problems.push(`${s.name} and ${seen[s.addr].name} both use address ${s.addr}.`); left.push(s); } else { seen[s.addr] = s; pins[s.key] = {}; }
  });

  const fits = list.filter(s => !left.includes(s));
  fits.forEach(s => {
    const p = { ...pins[s.key], sda: C3.sda, scl: C3.scl };
    s.wires.forEach(([from, to]) => rows.push({ sensor: s, from, to: to.replace(/\{(\w+)\}/g, (_, k) => p[k]) }));
  });

  const notes = [];
  const i2c = fits.filter(isI2c);
  if (i2c.length > 1) notes.push(`${i2c.map(s => s.name).join(', ')} share the same two wires (I²C). Their addresses differ, so that works.`);
  const five = fits.filter(s => s.volt.startsWith('5'));
  if (five.length) notes.push(`${five.map(s => s.name).join(' and ')} need${five.length > 1 ? '' : 's'} the 5V pin. The others go on 3V3.`);
  const mains = fits.filter(s => s.power === 'mains');
  if (mains.length) notes.push(`Use USB power: ${mains.map(s => s.name).join(', ')} would empty a battery quickly.`);
  else if (fits.length) notes.push('Every sensor here is modest enough for a battery. For that, use an H2 on Zigbee, or a C3 that sleeps between readings. The pins below are for a C3 Super Mini.');
  if (fits.some(s => s.group === 'climate' && isI2c(s) && s.key !== 'mlx90614')) notes.push('Keep the temperature sensor a few centimetres from the ESP32 and any radar, with its own vent, or it reads too warm.');
  if (fits.some(s => s.key === 'ds18b20')) notes.push('The DS18B20 needs a 4.7 kΩ resistor between its data wire and 3V3.');
  if (fits.some(s => s.key === 'miflora') && fits.some(s => s.key !== 'miflora')) notes.push('Bluetooth listening takes memory and radio time. If the board gets unreliable, give it its own C3.');

  return { list, fits, rows, problems, notes, yaml: fits.length ? yamlFor(fits, pins) : '' };
}

function yamlFor(fits, pins) {
  const lists = ['uart', 'one_wire', 'binary_sensor', 'sensor', 'switch'];
  const sec = {};
  fits.forEach(s => Object.entries(s.yaml(pins[s.key])).forEach(([k, v]) => (sec[k] = sec[k] || []).push(v)));
  const indent = t => t.split('\n').map(l => '  ' + l).join('\n');
  let out = `esphome:
  name: my-sensor
  friendly_name: My sensor

esp32:
  variant: esp32c3
  framework:
    type: esp-idf

logger:
  hardware_uart: USB_SERIAL_JTAG

api:
  encryption:
    key: !secret api_key

ota:
  - platform: esphome

wifi:
  ssid: !secret wifi_ssid
  password: !secret wifi_password
  output_power: 8.5dB  # helps the Super Mini's weak antenna
`;
  if (fits.some(s => s.bus === 'i2c')) out += `\ni2c:\n  sda: ${C3.sda}\n  scl: ${C3.scl}\n`;
  const order = Object.keys(sec).sort((a, b) => (lists.indexOf(a) + 1 || 1.5) - (lists.indexOf(b) + 1 || 1.5));
  order.forEach(k => { const body = sec[k].filter(Boolean); out += `\n${k}:\n` + (body.length ? body.map(indent).join('\n') + '\n' : ''); });
  return out;
}
