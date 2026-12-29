'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const source=fs.readFileSync('Four-of-a-kind.html','utf8').split('<script>')[1].split('</script>')[0];
const test=quiet=>{
 const store={},event={};
 const el=id=>store[id]??={setAttribute(k,v){this[k]=v}};
 const document={getElementById:el,querySelector:el};
 const scope=vm.createContext({atob,DataView,Uint8Array,document,requestAnimationFrame(f){event.cb=f;return 1},cancelAnimationFrame(){event.cb=null},matchMedia(){return {matches:quiet}}});
 vm.runInContext(source,scope);
 let placement=()=>[0,1,2,3].map(k=>el('p'+k).transform);
 let start=placement(),slider=el('input');
 assert.equal(el('play')['aria-label'],quiet?'Play':'Pause');
 if(quiet)el('film').onclick();
 for(let j=0;j<720;j++){
    event.cb(j*1000/60);
    for(const q of placement())assert(!/NaN|Inf|undefined/.test(q));
 }
 for(const t of [0,2.9,4.4,6]){
   slider.value=t;slider.oninput();
   let p=placement();
   if(t===4.4)assert.equal(new Set(p).size,1);
   if(t===0||t===6)assert.deepEqual(p,start);
   if(t===2.9)assert.equal(new Set(p.map(a=>a.split(' ').slice(0,4).join(' '))).size,1);
 }
 el('speed').onclick();assert.equal(el('speed').textContent,'0.4×');
 el('play').onclick();event.cb(0);event.cb(50);assert(Math.abs(slider.value-.02)<1e-5);
};
test(true);test(false);
console.log('PASS both motion settings, scrub, slow motion, 4 aligned silhouettes, registration, loop');
