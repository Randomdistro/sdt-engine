'use strict';
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const source = fs.readFileSync(path.join(__dirname, 'HTML_SDT_Website/sdt-shell.js'), 'utf8');
const mirror = fs.readFileSync(path.join(__dirname, '../docs/sdt-shell.js'), 'utf8');
assert.equal(source, mirror);
function mount(code, responses) {
  let count = 0;
  const doc = {activeElement:null, addEventListener(){}};
  const win = {location:{href:''}};
  function el(tag, cls, content) {
    const classes = new Set(), listeners = {}, children = [];
    let html = '';
    return {tag, children, value:'', content, listeners,
      classList:{add:c=>classes.add(c),remove:c=>classes.delete(c),contains:c=>classes.has(c)},
      appendChild(n){children.push(n);},setAttribute(){},contains(){return false;},
      set textContent(v){html=v;children.length=0;},get textContent(){return html;},
      set innerHTML(v){html=v;children.length=0;},get innerHTML(){return html;},
      addEventListener(k,fn){listeners[k]=fn;},blur(){doc.activeElement=null;},
      querySelectorAll(){return Array.from(html.matchAll(/<a href="([^"]+)"/g),m=>({getAttribute:()=>m[1],classList:{toggle(){}},scrollIntoView(){}}));}
    };
  }
  const block = code.slice(code.indexOf('  function buildSearch()'),code.indexOf('  var panels ='));
  const wrap = new Function('el','document','window','fetch',block+';return buildSearch();')(el,doc,win,()=>{const response=responses[count++];return response instanceof Error?Promise.reject(response):Promise.resolve(response);});
  const [input,out]=wrap.children;
  return {input,out,doc,win,requests:()=>count, focus(){doc.activeElement=input;input.listeners.focus();},
    query(q){doc.activeElement=input;input.value=q;input.listeners.input();}};
}
const wait=async()=>{for(let i=0;i<12;i++)await Promise.resolve();};
const row={u:'theory.html',t:'<img src=x onerror=alert(1)> needle',h:'<b>head</b>',b:'a body'};
const response=j=>({ok:true,json:()=>Promise.resolve(j)});
async function run(code){
  const tests=[];
  let a=mount(code,[new Error('offline'),response([row])]);
  a.query('needle'); await wait(); a.query('needle'); await wait();
  assert.equal(a.requests(),2,'Transient failure must retry');
  assert.match(a.out.innerHTML,/&lt;img/,'Title must be escaped');
  assert.doesNotMatch(a.out.innerHTML,/<img|<b>head/,'Untrusted content must not become markup');
  tests.push('retry and safe title/snippet');
  a.input.listeners.keydown({key:'Enter',preventDefault(){}});
  assert.equal(a.win.location.href,'theory.html');tests.push('Enter opens first result');
  a=mount(code,[{ok:false,status:503,json:()=>Promise.resolve([row])},response([row])]);
  a.query('needle');await wait();a.query('needle');await wait();
  assert.equal(a.requests(),2);tests.push('HTTP error retries');
  a=mount(code,[response([{...row,u:'javascript:alert(1)'}]),response([row])]);
  a.query('needle');await wait();a.query('needle');await wait();
  assert.equal(a.requests(),2);assert.doesNotMatch(a.out.innerHTML,/javascript:/);tests.push('unsafe destination rejected');
  a=mount(code,[response({bad:true}),response([row])]);a.query('needle');await wait();a.query('needle');await wait();assert.equal(a.requests(),2);tests.push('invalid index retries');
  a=mount(code,[response([row])]);a.query('needle');a.input.listeners.keydown({key:'Escape'});await wait();assert.equal(a.out.classList.contains('sdtq-open'),false);tests.push('Escape prevents asynchronous reopening');
  return tests;
}
run(source).then(t=>console.log('PASS: '+t.join('; '))).catch(e=>{console.error(e);process.exitCode=1;});
