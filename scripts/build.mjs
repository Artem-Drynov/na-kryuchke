import { readFile, writeFile, mkdir, copyFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';

const root = new URL('../', import.meta.url);
const pages = ['index', 'catalog', 'product', 'delivery', 'about', 'fishing'];
await mkdir(new URL('dist/', root), { recursive: true });
for (const name of ['data.js', 'shop-info.js']) {
  await copyFile(new URL(`src/${name}`, root), new URL(`dist/${name}`, root));
}
const versions = {};
for (const name of ['app.js', 'grid.css', 'data.js', 'shop-info.js']) {
  versions[name] = createHash('sha256').update(await readFile(new URL(`dist/${name}`, root))).digest('hex').slice(0, 10);
}
for (const page of pages) {
  let html = await readFile(new URL(`src/pages/${page}.html`, root), 'utf8');
  for (const [name, version] of Object.entries(versions)) {
    html = html.replace(new RegExp(`((?:src|href)="${name.replace('.', '\\.')})(?:\\?v=[^" ]*)?"`, 'g'), `$1?v=${version}"`);
  }
  await writeFile(new URL(`dist/${page}.html`, root), html);
}
console.log('Собраны 6 страниц. Мок-данные загружены из JavaScript.');
