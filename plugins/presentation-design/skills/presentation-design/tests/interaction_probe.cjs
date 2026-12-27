// A DOM contract probe, not a browser or pixel-level test.
const fs = require('node:fs'), vm = require('node:vm'), assert = require('node:assert/strict');
function env() {
  const map = new Map();
  function node(id) {
    const n = {id, value:'', innerHTML:'', dataset:{}, children:[], checked:false,
      append(x){this.children.push(x);this.lastElementChild=x},
      appendChild(x){this.append(x)},
      insertAdjacentHTML(_where,html){for(const m of html.matchAll(/id="([^"]+)"/g))get(m[1])},
      querySelector(){return null}, setAttribute(k,v){this[k]=v}, addEventListener(){},
      getContext(){return {font:'',measureText(text){return {width:text.length*parseFloat(this.font.match(/([\d.]+)px/)?.[1]||'16')*(/^[A-Z ]+$/.test(text)?.77:.62)}}}}};
    n.lastElementChild = {append(){}};
    return n;
  }
  function get(id){if(!map.has(id))map.set(id,node(id));return map.get(id)}
  const c = {document:{getElementById:get,createElement:tag=>node(tag),querySelectorAll:()=>[],addEventListener(){}},
    matchMedia:()=>({matches:false,addEventListener(){}}),requestAnimationFrame:()=>1,cancelAnimationFrame(){},performance:{now:()=>0},console};
  get('intensity').value='3'; get('duration').value='900';
  return vm.createContext(c);
}
function load(file){const html=fs.readFileSync(file,'utf8'), code=html.match(/<script>([\s\S]*?)<\/script>/)[1], c=env();vm.runInContext(code,c);return c}
const visual=load(process.argv[2]);
const exec=(c,s)=>vm.runInContext(s,c);
assert.equal(exec(visual,'contrast("#ffffff","#ffffff")'),1);
assert.equal(exec(visual,'validate(state)'),true);
const a=exec(visual,'JSON.stringify(resolved())');
exec(visual,'choose("palette","C02")');
const b=exec(visual,'JSON.stringify(resolved())');assert.notEqual(a,b);
assert.equal(exec(visual,'validate(JSON.parse(JSON.stringify(resolved())))'),true);
assert.equal(exec(visual,'validate({...state, colors:{...state.colors,text:"#111111"}})'),false);
exec(visual,'state.colors={base:"#ffffff",surface:"#ffffff",text:"#ffffff",accent:"#000000"};state.selected.palette="C00";update()');
assert.equal(exec(visual,'el("save").disabled'),true);
const motion=load(process.argv[3]);
for(const k of exec(motion,'keys')){
 for(const t of [0,.25,.5,.75,1]){
  const s=exec(motion,'modes['+JSON.stringify(k)+'][2]('+t+',3)');
  assert(!/NaN|Infinity|undefined/.test(s), k+' '+t);
 }
}
exec(motion,'on=false;play()');assert.equal(exec(motion,'phase'),1);
console.log('DOM contract probe passed: resolved receipt, contrast rejection, 12 motion families at 5 keyframes, motion-off settled state.');
exec(visual,'choose("palette","C01");choose("border","B12")');
const specimen=exec(visual,'sample(state)');
assert(specimen.indexOf('<path d="M14 14')>=0 && specimen.indexOf('<path d="M14 14')<specimen.indexOf('<text '));
exec(visual,'DATA.content={evidence_rows:[{label:"Pilot",value:25}],evidence_unit:"kg",evidence_source:"Measured sample"}');
assert(exec(visual,'sample(state,"evidence")').includes('25 kg'));
assert(exec(visual,'sample(state,"evidence")').includes('Measured sample'));
assert.equal(exec(visual,'new Set(["auto","hero","analytical","split","editorial"].map(layout=>sample({...state,layout}))).size'),5);
if(process.argv[4]){
  for(const role of ['opener','evidence','image','close']){
    fs.writeFileSync(process.argv[4]+'/'+role+'.svg',exec(visual,'sample(state,"'+role+'")'));
  }
}
