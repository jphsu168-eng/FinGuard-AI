"use strict";
// Unit tests for the shipped policy and view functions. No browser or external packages.
const fs=require("node:fs"),assert=require("node:assert/strict"),test=require("node:test");
const path=require("node:path"),vm=require("node:vm");
const {authorize,verifyJournal}=require("../src/finguard/ui/controls.js");
const html=fs.readFileSync(path.join(process.argv[2],"FinGuard-AI.html"),"utf8");
const raw=html.split('id="data">')[1].split('</script>')[0];
const config=JSON.parse(raw),packet=config.cases[0],reviewer=config.role;
const note="Simulated review. Verify supporting records.";
const decide=(role=reviewer,events=[],confirmed=true,action="Escalate")=>
  authorize(packet,events,config,role,action,"Test Reviewer",note,confirmed);
test("Every alert matches its Python digest",async()=>{
  for (const p of config.cases)await verifyJournal(p,[],config);
});
test("Role and confirmation gates",async()=>{
  for (const r of ["AI","Internal Auditor","Financial Crime Investigator"])await assert.rejects(decide(r));
  await assert.rejects(decide(reviewer,[],false));
  await assert.rejects(decide(reviewer,[],true,"Close automatically"));
});
test("Sequential review and tamper rejection",async()=>{
  const request=await decide(reviewer,[],true,"Request evidence");
  const decision=await decide(reviewer,[request]);
  assert.equal((await verifyJournal(packet,[request,decision],config)).final,true);
  await assert.rejects(decide(reviewer,[request,decision]));
  await assert.rejects(verifyJournal({...packet,raw:packet.raw+" "},[],config));
  await assert.rejects(verifyJournal(packet,[decision],config));
  if(process.argv[3])fs.writeFileSync(process.argv[3],JSON.stringify([request,decision]),{flag:"wx"});
  decision.row[6]="A modified decision.";
  await assert.rejects(verifyJournal(packet,[request,decision],config));
});
test("View functions and filters with mocked document and storage",async()=>{
  const nodes={},get=id=>nodes[id]??={value:"",textContent:"",innerHTML:"",querySelector:()=>get("content")};
  get("data").textContent=raw;
  const context=vm.createContext({document:{getElementById:get,addEventListener(){}},crypto,TextEncoder,
    window:{addEventListener(){}},localStorage:{getItem:()=>null},console});
  const run=code=>vm.runInContext(code,context);
  await run(html.split("<script>")[1].split("</script>")[0]);
  assert.match(get("main").innerHTML,/Monthly outflows/);
  get("search").value=JSON.parse(packet.raw).id;run("list()");
  assert.equal(get("count").textContent,1);
  for(const tab of ["Transactions","Evidence","Report"]){
    await run("tab="+JSON.stringify(tab)+";render()");
    assert.match(get("main").innerHTML,/T-[0-9]+/);
  }
  assert.match(run("readable(item(),[])"),/Human review required/);
  assert.match(run("models()"),/Isolation Forest/);
  assert.match(run("audit(item(),[])"),/Snapshot integrity/);
  assert.match(run("esc('<tag>')"),/&lt;tag&gt;/);
});
