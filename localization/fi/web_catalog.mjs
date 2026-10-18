// Read existing web localization systems without requiring application startup.
import fs from 'node:fs';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';
const root = fileURLToPath(new URL('../../', import.meta.url));
const context = vm.createContext({});
vm.runInContext(fs.readFileSync(root + 'resources/web/data/text.js', 'utf8'), context);
const locales = root + 'src/slic3r/GUI/DeviceWeb/device_page/locales/';
const load = name => JSON.parse(fs.readFileSync(locales + name + '.json', 'utf8'));
console.log(JSON.stringify({
  legacy: { en: context.LangText.en, sv: context.LangText.sv_SE, fi: context.LangText.fi_FI },
  device: { en: load('en'), sv: load('sv_SE'), fi: load('fi_FI') },
}));
