const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs');
const {FishingEngine}=require('./dist/fishing-engine.js');
const context={Intl,document:{querySelector(){}}};vm.createContext(context);vm.runInContext(fs.readFileSync('dist/data.js','utf8'),context);
const totals=vm.runInContext('CommerceMath.totals(890,5)',context);assert.equal(totals.saving,45);assert.equal(totals.total,845);assert.equal(totals.total+totals.saving,890);
for(const sum of [0,490,890,6490,20001])for(const percent of [0,5,7,10,15]){const t=vm.runInContext(`CommerceMath.totals(${sum},${percent})`,context);assert.equal(t.total+t.saving,sum)}
const g=new FishingEngine(()=>.01);g.action();g.power=10;g.action();const short=g.landing;const farther=new FishingEngine(()=>.01);farther.action();farther.power=90;farther.action();assert.ok(farther.landing.y<short.y);assert.notEqual(farther.landing.x,short.x);
function land(game){game.action();game.power=game.place.target;game.action();for(let i=0;i<1000&&['casting','waiting'].includes(game.state);i++)game.tick(.02);assert.equal(game.state,'bite');game.action();for(let i=0;i<2000&&game.state==='fighting';i++){if(game.tension>64)game.holding=false;if(game.tension<38)game.holding=true;game.tick(.02)}assert.equal(game.result.kind,'caught')}
for(const spot of ['reeds','bay','deep']){const game=new FishingEngine(()=>.01);game.setup(spot,game.place.bait);game.setup(spot,game.place.bait);land(game);assert.ok(game.result.length>0);assert.equal(game.catches,1);assert.equal(game.result.spot,spot)}
const practice=new FishingEngine(()=>.99);practice.training=true;land(practice);assert.equal(practice.attempts,0);assert.equal(practice.catches,0);assert.equal(practice.result.bonus,0);assert.equal(practice.history.length,0);
const slow=new FishingEngine();slow.action();slow.tick(.25);assert.ok(Math.abs(slow.elapsed-.25)<.0001);
const fish1=new FishingEngine(()=>.01),fish2=new FishingEngine(()=>.01);fish1.setup('reeds','worm');fish2.setup('deep','spinner');land(fish1);land(fish2);assert.notEqual(fish1.result.fish,fish2.result.fish);
console.log('PASS: consistent rounding, power controls landing, three species can be landed, training has no rewards/statistics, low-frame-rate time');
