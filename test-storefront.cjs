const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const app = fs.readFileSync('dist/app.js', 'utf8');
let merchandiseTotal = 0;
const context = { cartTotals: () => ({ total: merchandiseTotal }), delivery: 'courier' };
vm.createContext(context);
vm.runInContext(fs.readFileSync('dist/shop-info.js', 'utf8'), context);
vm.runInContext(app.match(/function deliveryTotals\(\)\{[^\n]+\}/)[0], context);
for (const [total, shipping, payable] of [[4999, 290, 5289], [5000, 0, 5000], [4845, 290, 5135]]) {
  merchandiseTotal = total;
  const actual = context.deliveryTotals();
  assert.equal(actual.shipping, shipping);
  assert.equal(actual.payable, payable);
}
context.delivery = 'pickup';
merchandiseTotal = 110;
assert.equal(context.deliveryTotals().payable, 110);
for (const page of fs.readdirSync('dist').filter(name => name.endsWith('.html'))) {
  const html = fs.readFileSync('dist/' + page, 'utf8');
  const text = html.replace(/<[^>]+>/g, ' ');
  assert.doesNotMatch(text, /демо|макет|демонстр|оплата не подключена/iu, page);
  assert.ok(html.indexOf('shop-info.js') < html.indexOf('app.js'), page);
}
assert.doesNotMatch(app, /демо|макет|демонстр/iu);
assert.doesNotMatch(fs.readFileSync('dist/retail.js', 'utf8'), /демо|макет|демонстр/iu);
console.log('PASS: shipping threshold after discounts, free pickup, storefront copy and script order');
