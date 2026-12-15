/* ===== 12/15 가격 조정: 낚싯대 빼고 25% 인하 · 캐릭터 옷은 코인 대신 점수로 해금 ===== */
(function(){const cut=v=>{const n=v*.75;return n>=1000?Math.round(n/100)*100:n>=100?Math.round(n/10)*10:Math.max(1,Math.round(n))};
  const x=o=>{if(o&&typeof o.price==='number'&&o.price>0)o.price=cut(o.price)};
  try{for(const g in TK)TK[g].forEach(x)}catch(e){}
  [GLASSES,HATS,PETS,BAITS,FOODS,WEAR].forEach(a=>{try{a.forEach(x)}catch(e){}});
  [PET,CHUM,XRAY,CHAIR,VEST].forEach(o=>{try{x(o)}catch(e){}});
  /* 코인으로 사던 캐릭터 → 누적 점수로 해금 (이미 산 사람은 그대로) */
  const LK_PTS={camper:1000,vacation:1500,knit:2000,captain:4000,frog:6000,dino:12000};
  try{LOOKS.forEach(l=>{const n=LK_PTS[l.id];if(!n)return;delete l.price;l.cond=`누적 점수 ${n.toLocaleString('ko-KR')}점`;
    l.ok=()=>!!(save.lkBuy&&save.lkBuy[l.id])||save.pts>=n;l.prog=()=>`${Math.min(save.pts,n).toLocaleString('ko-KR')} / ${n.toLocaleString('ko-KR')}점`})}catch(e){}
})();
