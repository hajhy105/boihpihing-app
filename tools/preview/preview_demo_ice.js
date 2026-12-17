/* 미리보기 전용: 아이스박스를 여러 어종으로 가득 채우기 (앱에는 안 들어감) */
try{if(!Array.isArray(save.ice))save.ice=[];if(save.ice.length<20){const pool=FISH.filter(f=>!f.boss&&!f.kind&&f.name);const want=['참돔','방어','광어','우럭','감성돔','고등어','전갱이','농어','삼치','볼락','갑오징어','참다랑어','벵에돔','돌돔','학꽁치','쥐노래미','부시리','숭어','도다리','갈치'];
  const pick=want.map(n=>pool.find(f=>f.name===n)).filter(Boolean);for(const f of pool){if(pick.length>=20)break;if(!pick.includes(f))pick.push(f)}
  save.ice=pick.slice(0,20).map(f=>({id:f.id,w:+(f.min+(f.max-f.min)*(.35+Math.random()*.5)).toFixed(2)}));save.iceGift=2;store()}}catch(e){console.warn('ice demo',e)}
