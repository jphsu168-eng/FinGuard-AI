"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const {verifyJournal} = require("../src/finguard/ui/controls.js");
const root = process.argv[2];
const html = fs.readFileSync(path.join(root,"index.html"),"utf8");
const raw = html.split('id="data">')[1].split("</script>")[0];
const payload = JSON.parse(raw);

test("The publish folder contains only reviewed website assets",()=>{
  assert.deepEqual(fs.readdirSync(root).sort(),[".nojekyll","LICENSE.txt","index.html"]);
  assert.match(html,/connect-src 'none'/);
  assert.doesNotMatch(html,/evaluation_labels|BEGIN PRIVATE KEY|https?:\/\//);
  assert.match(html,/All rights reserved/);
  assert.equal(payload.demo,true);
});
test("The public sample contains eight intact drafts and no reviewer history",async()=>{
  assert.equal(payload.cases.length,8);
  assert.equal(JSON.parse(payload.cases[0].raw).id,"ALT-00398");
  for(const p of payload.cases){
    assert.equal((await verifyJournal(p,[],payload)).final,false);
    const report = JSON.parse(p.raw);
    assert.equal(report.status,"Human review required");
    assert.equal(report.reviewJournal,undefined);
  }
});
test("The demo uses a fixed alias, selectable reasons and tab storage",async()=>{
  const nodes={},get=id=>nodes[id]??={value:"",innerHTML:"",textContent:"",querySelector:get,
    showModal(){this.open=true},close(){this.open=false},replaceWith(n){nodes[n.id]=n}};
  get("data").textContent=raw;
  const records=new Map();
  const sessionStorage={getItem:k=>records.get(k),setItem:(k,v)=>records.set(k,v)};
  const document={getElementById:get,querySelector:get,addEventListener(){},
    createElement:()=>({options:[],add(o){this.options.push(o)}})};
  const ctx=vm.createContext({crypto,TextEncoder,document,window:{addEventListener(){}},sessionStorage,
    Option:function(label,value){this.value=value},clearTimeout(){},setTimeout(){}});
  const run=src=>vm.runInContext(src,ctx);
  await run(html.split("<script>")[1].split("</script>")[0]);
  get("role").value=payload.role;
  run("showReview()");
  assert.equal(get("alias").readOnly,true);
  get("action").value="Request evidence";
  get("demoReason").value=get("demoReason").options[1].value;
  get("confirm").checked=true;
  await get("review").onsubmit({preventDefault(){}});
  assert.equal(records.size,1);
  const events=JSON.parse([...records.values()][0]);
  assert.equal(events[0].row[5],"Demo Reviewer");
  assert.equal((await verifyJournal(payload.cases[0],events,payload)).final,false);
});
