// Run after pnpm install in src/slic3r/GUI/DeviceWeb/device_page.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';
import i18next from '../../src/slic3r/GUI/DeviceWeb/device_page/node_modules/i18next/dist/esm/i18next.js';

const root = fileURLToPath(new URL('../../', import.meta.url));
const locale = JSON.parse(fs.readFileSync(root + 'src/slic3r/GUI/DeviceWeb/device_page/locales/fi_FI.json', 'utf8'));
const i18n = i18next.createInstance();
await i18n.init({ lng: 'fi_FI', fallbackLng: 'en', returnEmptyString: false,
  interpolation: { escapeValue: false }, resources: { fi_FI: { translation: locale } } });

for (const count of [0, 1, 2, 21]) {
  assert.equal(i18n.t('Delete {{count}} Filaments', { count }),
    `Poista ${count} ${count === 1 ? 'filamentti' : 'filamenttia'}`);
  assert.equal(i18n.t('Synced {{count}} new filaments to cloud.', { count }),
    `Synkronoitu ${count} ${count === 1 ? 'uusi filamentti' : 'uutta filamenttia'} pilveen.`);
}
assert.equal(i18n.t('Drying: {{date}}', { date: '16.9.2026' }), 'Kuivaus: 16.9.2026');
assert.equal(i18n.t('Cloud push failed: {{op}} — {{message}}', { op: 'test', message: 'virhe' }),
  'Lähetys pilveen epäonnistui: test — virhe');
assert.equal(i18n.t('Quantity'), 'Määrä');
assert.equal(i18n.t('External Spool'), 'Ulkoinen kela');

// Exercise the existing DOM translation entry point and its English fallback.
let query = 'fi_FI';
const storage = new Map();
const nodes = [{ attrs: { tid: 't1' } }, { attrs: { tid: 't279' } }];
const placeholder = { attrs: { 'data-ph-tid': 't253' } };
const wrap = node => ({
  attr: (key, value) => value === undefined ? node.attrs[key] : (node.attrs[key] = value),
  html: value => { node.text = value; },
});
const sandbox = {
  GetQueryString: () => query,
  localStorage: { setItem: (k, v) => storage.set(k, v), getItem: k => storage.get(k) },
  $: value => value === '.trans' ? nodes : value === '[data-ph-tid]'
    ? { each: fn => fn.call(placeholder) } : wrap(value),
};
vm.createContext(sandbox);
vm.runInContext(fs.readFileSync(root + 'resources/web/data/text.js', 'utf8'), sandbox);
sandbox.TranslatePage();
assert.equal(nodes[0].text, 'Tervetuloa Bambu Studioon');
assert.equal(nodes[1].text, 'Virtauskerroin');
assert.equal(placeholder.attrs.placeholder, 'Hae filamentin nimellä ja tyypillä');
query = null;
assert.equal(sandbox.GetCurrentTextByKey('t279'), 'Virtauskerroin');
query = 'unsupported';
sandbox.TranslatePage();
assert.equal(nodes[0].text, 'Welcome to Bambu Studio');
console.log('Finnish web translation, interpolation, plural, persistence and fallback checks passed');

// The static Device Web backend loads the generated locale through a script.
const staticRoot = root + 'src/slic3r/GUI/DeviceWeb/DeviceWebHtml/web/';
const page = { URLSearchParams, location: { search: '?lang=fi_FI' } };
page.window = page;
vm.createContext(page);
page.document = {
  createElement: () => ({}),
  head: { appendChild: script => {
    vm.runInContext(fs.readFileSync(staticRoot + script.src, 'utf8'), page);
    script.onload();
  } },
};
vm.runInContext(fs.readFileSync(staticRoot + 'js/i18n.js', 'utf8'), page);
await page.BBL.i18n.init();
assert.equal(page.BBL.i18n.language, 'fi_FI');
assert.equal(page.BBL.t('Manual pull required'), 'Vedä filamentti ulos käsin');
assert.equal(page.BBL.t('Associated AMS: {{count}}', { count: 2 }), 'Liitetyt AMS-yksiköt: 2');
assert.equal(JSON.stringify(locale), JSON.stringify(
  vm.runInNewContext(fs.readFileSync(staticRoot + 'locales/fi_FI.js', 'utf8'),
    { window: { BBL: { i18n: { register: (_code, translation) => translation } } } }),
));
console.log('Finnish static Device Web locale loading and catalog parity checks passed');
