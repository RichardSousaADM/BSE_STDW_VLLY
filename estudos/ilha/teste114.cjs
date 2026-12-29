const assert=require('node:assert/strict')
const m=require('./dist/mare114.js')
for(let zone of ['garden','farm','ridge']){
 let k={kills:0},coins=0
 for(let i=0;i<70;i++){
  let f=m.spawn(k.kills,zone)
  assert.equal(f.kind===6,i%7===6)
  assert(m.types[f.kind].drop<3)
  for(let j=0;j<30&&f.hp;j++){
   assert(Number.isFinite(m.move(f,40,.04).step))
   m.hit(f,38,2)
  }
  assert.equal(f.hp,0)
  coins+=m.reward(k,f,Math.floor(i/7)+1).coins
  k=JSON.parse(JSON.stringify(k))
 }
 assert.equal(coins,200)
 assert.equal(Object.keys(k.bestiary).length,7)
}
let f=m.spawn(6,'farm')
f.charge=.6
assert(m.hit(f,14,2).bonus)
assert.equal(f.charge,0)
assert.equal(f.hp,18)
console.log('210 vitórias, recompensas, chefes, contra-ataque e persistência OK')
