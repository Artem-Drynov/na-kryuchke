const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const context={Intl,document:{querySelector(){}}};vm.createContext(context);vm.runInContext(fs.readFileSync('dist/data.js','utf8'),context);
const data=vm.runInContext('items',context);assert.equal(data.length,8);
for(const item of data){assert.ok(item.source.startsWith('https://carptravel.ru/catalog/'));assert.ok(item.photos.length>=1);for(const photo of item.photos)assert.ok(fs.existsSync('dist/'+photo));const markup=vm.runInContext(`productArt(items.find(i=>i.id===${item.id}))`,context);assert.ok(markup.startsWith('<img '));assert.ok(!markup.includes('<svg'))}
const pages=fs.readdirSync('dist').filter(f=>f.endsWith('.html'));assert.equal(pages.length,6);
for(const file of pages){const html=fs.readFileSync('dist/'+file,'utf8');assert.ok(!html.includes('4:20'));for(const m of html.matchAll(/(?:href|src)="([^"#?]+)[^"]*"/g)){if(m[1].startsWith('http'))continue;assert.ok(fs.existsSync('dist/'+m[1]),file+' -> '+m[1])}}
assert.equal(pages.reduce((n,file)=>n+(fs.readFileSync('dist/'+file,'utf8').match(/0?4:30/g)||[]).length,0),2);
assert.equal((fs.readFileSync('dist/about.html','utf8').match(/0?4:30/g)||[]).length,2);
assert.ok(fs.readFileSync('dist/delivery.html','utf8').includes('id="deliveryCartOpen"'));
console.log('PASS: eight photo products, local galleries, six pages and links, delivery page, exactly two 4:30 mentions');
