const t=require('/tmp/na/topojson-client-3.1.0/package/dist/topojson-client.js'),w=JSON.parse(require('fs').readFileSync('/tmp/na/world-atlas-2.0.2/package/countries-10m.json'));
const o={};for(const g of w.objects.countries.geometries)if(['410','408'].includes(g.id)){const f=t.feature(w,g).geometry;o[g.id]=(f.type==='Polygon'?[f.coordinates]:f.coordinates).map(p=>p[0])}
require('fs').writeFileSync('kr.json',JSON.stringify(o));console.log(Object.entries(o).map(([k,v])=>k+':'+v.length));
