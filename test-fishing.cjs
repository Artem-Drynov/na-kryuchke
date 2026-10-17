const assert=require('node:assert/strict');
const {FishingEngine}=require('./dist/fishing-engine.js');
function tick(g,seconds){for(let t=0;t<seconds;t+=.02)g.tick(.02)}
function cast(g,power=45){g.action();g.power=power;g.action();tick(g,1.1)}
function bite(g){cast(g);tick(g,9);assert.equal(g.state,'bite')}
// Deterministic random values exercise actual probability branches.
const empty=new FishingEngine(()=>.99);cast(empty);tick(empty,9);assert.equal(empty.result.kind,'empty');assert.equal(empty.result.bonus,0);
const snag=new FishingEngine(()=>.01);cast(snag,0);tick(snag,9);assert.equal(snag.result.kind,'snag');
const early=new FishingEngine(()=>.01);cast(early);early.action();assert.equal(early.result.kind,'early');
const missed=new FishingEngine(()=>.01);cast(missed);tick(missed,7);assert.equal(missed.result.kind,'miss');
function atBite(g){cast(g);while(g.state==='waiting')g.tick(.02);assert.equal(g.state,'bite')}
const broken=new FishingEngine(()=>.01);atBite(broken);broken.action();broken.holding=true;tick(broken,6);assert.equal(broken.result.kind,'lost');
const loose=new FishingEngine(()=>.01);atBite(loose);loose.action();tick(loose,6);assert.equal(loose.result.kind,'lost');
function land(g){atBite(g);g.action();for(let i=0;i<1800&&g.state==='fighting';i++){if(g.tension>66)g.holding=false;if(g.tension<36)g.holding=true;g.tick(.02)}assert.equal(g.result.kind,'caught');assert.equal(g.catches,1)}
const winner=new FishingEngine(()=>.01);land(winner);assert.equal(winner.result.bonus,5);
let calls=0;const noBonus=new FishingEngine(()=>++calls<4?.01:.99);land(noBonus);assert.equal(noBonus.result.bonus,0);
const cancelled=new FishingEngine();cast(cancelled);cancelled.cancel();assert.equal(cancelled.result.kind,'cancel');
const probability=new FishingEngine();probability.action();probability.power=45;probability.action();assert.ok(probability.chance<1);assert.ok(probability.chance>.5);
console.log('PASS: empty, snag, early strike, missed bite, broken/slack line, catch, bonus/no bonus, cancel, non-guaranteed probability');
