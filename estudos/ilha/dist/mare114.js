// Regras da vigília. Os índices 0 a 2 continuam válidos para as partidas antigas.
const mare114=(()=>{
 const types=[
  ['Mariposa da névoa',5,29,0,'Vem direto. Acerte antes que encoste.'],
  ['Caranguejo de vidro',9,21,1,'Use o alcance da espada para manter distância.'],
  ['Sentinela do eclipse',14,25,2,'Recue quando a barra vermelha crescer.'],
  ['Faísca do mangue',7,30,0,'Avança em zigue-zague e dispara perto de você.'],
  ['Tatu de âmbar',12,19,1,'A carapaça fecha de longe. Ataque quando ele se aproximar.'],
  ['Coruja do poente',10,26,2,'O primeiro golpe faz a coruja recuar. Persiga ou espere.'],
  ['Coroa das marés',22,18,2,'Chefe • Ganha velocidade com metade da vida. Desvie e contra-ataque.']
 ].map(([name,hp,speed,drop,hint])=>({name,hp,speed,drop,hint}))
 function spawn(wins,zone){
  const region={farm:0,garden:1,ridge:2}[zone]??0
  const index=wins%7
  const kind=index===6?6:(index%3+region+Math.floor(wins/7))%3+(index>=3?3:0)
  const {hp}=types[kind]
  return {kind,hp,max:hp,hit:-500,charge:0,age:0,stuck:0,to:'wild113'}
 }
 function move(f,d,dt){
  f.age+=dt
  let speed=types[f.kind].speed,side=0
  if(f.kind===3){if(d>48)side=Math.sin(6*f.age)*.82;else speed=59}
  if(f.kind===5&&f.hit>=0&&f.hp===f.afterFirst&&f.age<f.retreatUntil)speed=-35
  if(f.kind===6&&f.hp<=f.max/2)speed=37
  return {step:speed*dt,side}
 }
 function hit(f,d,power){
  const first=f.hp===f.max
  const bonus=f.charge>=.48
  const armor=f.kind===4&&d>34
  const damage=armor?Math.max(1,Math.floor(power/2)):power+(bonus?2:0)
  f.hp=Math.max(0,f.hp-damage)
  if(first&&f.kind===5){f.afterFirst=f.hp;f.retreatUntil=f.age+.6}
  if(bonus)f.charge=0
  return {bonus,armor}
 }
 function reward(k,f,day){
  k.kills++
  const counts=k.bestiary??={}
  counts[f.kind]=(counts[f.kind]||0)+1
  if(k.huntDay!==day){k.huntDay=day;k.today=0}
  k.today++
  return {ore:types[f.kind].drop,amount:f.kind===6?3:1,coins:(k.today===3?8:0)+(f.kind===6?12:0)}
 }
 return {types,spawn,move,hit,reward}
})()
if(typeof module!=='undefined'&&module.exports)module.exports=mare114
