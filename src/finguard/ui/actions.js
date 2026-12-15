function showDialog(title,body){
  $("dialog").innerHTML=`<div class="row"><h2>${esc(title)}</h2>${button("Close","close")}</div>${body}`;
  $("dialog").showModal();
}
function showSource(id){
  const e=item().evidence[id];
  showDialog(id,`<p>${e.source} · Synthetic source record</p>${Object.entries(e.record).map(([k,v])=>line(k.replaceAll("_"," "),k.endsWith("cents")?usd(v,true):v||"None recorded")).join("")}<p>Retrieved ${item().retrieved}</p><p>Source SHA-256</p><small class="code">${e.sha256}</small>`);
}
function showReview(){
  if($("role").value!==config.role){
    showDialog("Reviewer access required",`<p>Only the simulated Compliance Reviewer can record a decision. Read the findings and switch roles to proceed.</p><br>${button("Switch to Compliance Reviewer","switch","","primary")}`);
    return;
  }
  showDialog("Record human review",`<p>${item().case} · ${esc(item().customer.name)}</p><div class="note">${esc(item().recommendation)} A request for evidence keeps the review open. All other actions lock this assessment.</div>
  <form id="review"><label>Reviewer alias<input type="text" id="alias" maxlength="40" required placeholder="Use a fictional alias"></label>
  <label>Disposition<select id="action" required><option value="">Select an action</option>${config.actions.map(a=>`<option>${a}</option>`).join("")}</select></label>
  <label>Rationale or correction<textarea id="rationale" required minlength="12" maxlength="1000" rows="3" placeholder="Explain your assessment using synthetic evidence only."></textarea></label>
  <label><input type="checkbox" id="confirm" required> I reviewed the evidence and take responsibility for this action.</label>
  <p id="error" role="alert" style="color:#ac382c"></p><button type="submit" id="commit" class="primary">Record review</button></form>`);
  if(config.demo){
    $("alias").value="Demo Reviewer";
    $("alias").readOnly=true;
    const choices=document.createElement("select");
    choices.id="demoReason";
    choices.required=true;
    for(const reason of ["","Confirm payment purpose against the source records.","Review the KYC file before relying on the recorded profile.","Reassess priority because the monitoring indicators overlap.","Obtain additional evidence before disposition."]){
      choices.add(new Option(reason || "Choose a synthetic rationale",reason));
    }
    $("rationale").replaceWith(choices);
  }
  $("review").onsubmit=async e=>{
    e.preventDefault();
    const i=index,b=$("commit"),err=$("error");
    b.disabled=true;
    try{
      const prev=journal(i);
      const event=await authorize(packets[i],prev,config,$("role").value,$("action").value,config.demo?"Demo Reviewer":$("alias").value,$(config.demo?"demoReason":"rationale").value.replace(/\s+/g," "),$("confirm").checked);
      check(i===index && $("role").value===config.role && $("dialog").open && $("commit")===b,"Review context changed.");
      check(JSON.stringify(journal(i))===JSON.stringify(prev),"Case changed. Reopen the review.");
      storage().setItem(key(i),JSON.stringify([...prev,event]));
      $("dialog").close();section="Audit";render();
      notice(config.demo?"Demo review recorded in this tab.":"Review recorded locally. Export the journal for a durable copy.");
    }catch(ex){err.textContent=ex.message;b.disabled=false}
  };
}
function readable(c,events){
  return ["FinGuard AI | Financial crime investigation report","Synthetic data | Research prototype | Automated draft",
    c.case+" / "+c.id+" / "+c.customer.name,c.scope,c.customer.industry+" | "+c.customer.kind,
    "Indicators: "+c.flags.join(", "),c.assessment,"","Evidence assessment",
    ...c.findings.map(f=>[f.id+" | "+f.kind+" | "+f.status,f.text,f.method+". "+f.uncertainty,
        "Evidence: "+f.refs.join(", "),"Contrary evidence: "+(f.contrary.join(", ")||"None identified")].join("\n")),
    "Regulatory context",c.regulatory,"Next steps",c.recommendation,"Human review",
    ...events.map(e=>e.row.slice(1,7).join(" | ")),events.length?"End of journal":"Human review required",
    "Dataset: "+c.dataset,"Retrieved: "+c.retrieved,"Model: "+c.model,"Evidence register",
    ...Object.values(c.evidence).map(e=>e.reference+" | "+JSON.stringify(e.record)+" | "+e.sha256)].join("\n\n");
}
async function download(kind){
  const i=index,c=cases[i],events=journal(i),packet=packets[i];
  await verifyJournal(packet,events,config);
  const text=kind==="txt"?readable(c,events):JSON.stringify(kind==="journal"?events:
    {original:c,sha256:packet.sha,reviewJournal:events,modelArtifact:meta.artifact},null,2);
  const a=document.createElement("a");
  a.href=URL.createObjectURL(new Blob([text],{type:kind==="txt"?"text/plain":"application/json"}));
  a.download=c.case+(kind==="journal"?"-journal":"-report")+(kind==="txt"?".txt":".json");
  a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000);
}
function notice(msg){
  clearTimeout(timer);$("notice").textContent=msg;$("notice").hidden=false;
  timer=setTimeout(()=>$("notice").hidden=true,5500);
}
async function render(){
  const step=++epoch,c=item(),i=index;
  $("rail").innerHTML=["Cases","Models","Audit"].map(k=>button(icon(k)+k,"section",k,k===section?"on":"")).join("");
  list();
  let events=[],error="";
  try{events=journal();check(Array.isArray(events),"Invalid journal.")}
  catch{events=[];error="Browser storage is unavailable or unreadable. Review is locked."}
  const status=state(index);
  const tabs=["Overview","Transactions","Evidence","Report"];
  const overviewHeader=`<div class="row"><div class="actions"><span class="code">${c.id}</span>${tag(c.priority+" priority",c.priority)}</div><span id="status" class="muted">${status==="Pending"?"Human review required":status==="Requested"?"Evidence requested":status==="Recorded"?"Decision recorded":"Review blocked"}</span></div>
  <div class="row top"><div><h1>${esc(c.customer.name)}</h1><p>${c.customer.id} · ${esc(c.customer.industry)} · April 2026</p></div>
  ${status==="Recorded"?button("View decision","section","Audit","primary"):`<button id="reviewButton" class="primary" data-op="review" disabled>${icon("review")} Review case</button>`}</div>
  <div class="tabs">${tabs.map(t=>button(t==="Evidence"?t+" ("+Object.keys(c.evidence).length+")":t,"tab",t,t===tab?"on":"")).join("")}</div>`;
  const draw=()=>tab==="Overview"?overview(c):tab==="Transactions"?payments(c):tab==="Evidence"?findings(c):report(c,[]);
  $("main").innerHTML=`<div class="content"><div id="warning" role="alert"></div>${section==="Cases"?overviewHeader+draw():section==="Models"?models():audit(c,[])}<footer>Research prototype · Synthetic data · Local role simulation · Experimental model · Local LLM unavailable. No generative AI text.</footer></div>`;
  $("main").scrollTop=0;
  try{
    check(!error,error);
    await verifyJournal(packets[i],events,config);
    if(step!==epoch)return;
    if(section==="Cases" && tab==="Report" && events.length){
      $("main").querySelector(".content").innerHTML='<div id="warning" role="alert"></div>'+overviewHeader+report(c,events);
    }
    if(section==="Audit"){
      $("main").querySelector(".content").innerHTML=audit(c,events);
      $("integrity").innerHTML=tag("Hashes verified","ok");
    }
    if($("reviewButton"))$("reviewButton").disabled=false;
  }catch(ex){
    if(step!==epoch)return;
    $("warning").innerHTML=`<div class="note">Review locked. ${esc(ex.message)} Open the downloaded file in a modern browser with local storage and Web Crypto enabled.</div>`;
    if($("integrity"))$("integrity").textContent="Verification failed";
    if($("status"))$("status").textContent="Review blocked";
  }
}
document.addEventListener("click",async e=>{
  const b=e.target.closest("[data-op]");if(!b)return;
  const {op,v}=b.dataset;
  try{
    if(op==="case"){index=Number(v);section="Cases";tab="Overview";month=""}
    else if(op==="section")section=v;
    else if(op==="tab"){tab=v;month=""}
    else if(op==="month"){tab="Transactions";month=v}
    else if(op==="source")return showSource(v);
    else if(op==="close")return $("dialog").close();
    else if(op==="review")return showReview();
    else if(op==="switch"){$("role").value=config.role;$("dialog").close();return showReview()}
    else if(["txt","json","journal"].includes(op))return await download(op);
    await render();
  }catch(ex){notice(ex.message)}
});
$("search").oninput=list;
$("priority").onchange=$("state").onchange=list;
document.addEventListener("change",e=>{if(e.target.id==="month"){month=e.target.value;render()}});
window.addEventListener("storage",()=>{if($("dialog").open)$("dialog").close();render()});
if(config.demo){
  document.querySelector(".project").textContent="8 sample alerts · Tab-only reviews";
  document.querySelector(".badge").textContent="Synthetic demo";
  $("search").placeholder="Synthetic IDs only";
  $("search").autocomplete="off";
}
$("lens").innerHTML=icon("search");
render();
