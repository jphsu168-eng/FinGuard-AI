const $=id=>document.getElementById(id);
const config=JSON.parse($("data").textContent),meta=config.meta,packets=config.cases;
const cases=packets.map(p=>JSON.parse(p.raw));
const esc=x=>String(x).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const usd=(x,exact=false)=>new Intl.NumberFormat("en-US",{style:"currency",currency:"USD",maximumFractionDigits:exact?2:0,minimumFractionDigits:exact?2:0}).format(x/100);
const short=x=>new Intl.NumberFormat("en-US",{style:"currency",currency:"USD",notation:"compact",maximumFractionDigits:1}).format(x/100);
const pct=x=>x===null?"N/A":(100*x).toFixed(1)+"%";
const fixed=x=>x===null?"N/A":x.toFixed(3);
const months=["Jan","Feb","Mar","Apr"];
const paths={Cases:"M3 6h7l2 2h9v12H3z M3 6V4h7l2 2h8v2",Models:"M3 19h18 M6 15v-5 M12 15V4 M18 15V8",Audit:"M12 2 3 6v6q1 6 9 10 8-4 9-10V6z M8 12l3 3 5-6",search:"M17 17l5 5 M19 10a8.5 8.5 0 1 1-17 0 8.5 8.5 0 1 1 17 0",review:"M3 17v4h4L21 7l-4-4z M14 6l4 4",close:"M6 6l12 12M6 18 18 6"};
const icon=k=>`<svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="${paths[k]}"/></svg>`;
const button=(text,op,v="",style="")=>`<button class="${style}" data-op="${op}" data-v="${esc(v)}">${text}</button>`;
const tag=(s,style="")=>`<span class="pill ${style}">${esc(s)}</span>`;
const line=(a,b)=>`<div class="line"><div class="row"><span class="muted">${esc(a)}</span><strong>${esc(b)}</strong></div></div>`;
const table=(headers,rows)=>`<div class="scroll"><table><thead><tr>${headers.map(h=>`<th>${h}</th>`).join("")}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(v=>`<td>${v}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
const ref=id=>button(esc(id),"source",id,"link code");
let index=0, section="Cases", tab="Overview",month="",timer,epoch=0;
const item=()=>cases[index];
const key=i=>"FinGuard-v1:"+packets[i].sha;
function storage(){return config.demo ? sessionStorage : localStorage}
function journal(i=index){return JSON.parse(storage().getItem(key(i))||"[]")}
function state(i){
  try{const e=journal(i);return !e.length?"Pending":e[e.length-1].row[4]==="Request evidence"?"Requested":"Recorded"}
  catch{return "Blocked"}
}
function list(){
  const q=$("search").value.trim().toLowerCase(), f=$("priority").value,s=$("state").value;
  const results=[];
  cases.forEach((c,i)=>{
    const st=state(i);
    if((!f||c.priority===f)&&(!s||st===s)&&(!q||[c.customer.name,c.id,c.account.id,c.customer.id,c.case,...Object.keys(c.evidence)].join(" ").toLowerCase().includes(q))){
      results.push(button(`<div class="row"><span class="code">${c.id}</span>${tag(c.priority,c.priority)}</div><strong>${esc(c.customer.name)}</strong><div class="row muted"><span>${c.flags.length} indicator${c.flags.length===1?"":"s"} · ${st}</span><span>${usd(c.analysis.totals[3])}</span></div>`,"case",i,"alert"+(i===index?" active":"")));
    }
  });
  $("count").textContent=results.length;
  $("list").innerHTML=results.join("")||'<div class="card">No matching alerts. Adjust the filters.</div>';
}
function chart(a){
  const max=Math.max(a.expected,...a.totals)*1.23;
  return `<section class="card"><div class="row"><h3>Monthly outflows</h3><span class="muted">USD · 2026</span></div>
  <p class="legend">Expected ${usd(a.expected)} / month</p>
  <div class="chart"><div class="dash" style="bottom:${100*a.expected/max}%"></div>${a.totals.map((t,i)=>`<button class="bar" data-op="month" data-v="${i+1}" title="View ${months[i]} payments · ${usd(t,true)}" style="height:${100*t/max}%"><b>${short(t)}</b><span>${months[i]}</span></button>`).join("")}</div>
  <p>Select a bar to inspect the underlying payments.</p></section>`;
}
function overview(c){
  const a=c.analysis,x=a.features;
  return `<div class="kpis"><div><span>April outflows</span><b>${usd(a.totals[3])}</b><small>${a.counts[3]} outgoing payments</small></div><div><span>Expected monthly</span><b>${usd(a.expected)}</b><small>Declared in ${ref(c.kyc.id)}</small></div><div><span>Observed / expected</span><b style="color:var(--teal)">${x[0].toFixed(2)}×</b><small>${x[1].toFixed(2)}× prior average</small></div></div>
  <div class="grid">${chart(a)}<section class="card"><div class="row"><h3>Monitoring signals</h3>${tag(c.flags.length+" of 3","ok")}</div>
  ${[["Volume","Volume ratio",x[0],2],["Deviation","Deviation",a.z,3],["Anomaly","Isolation Forest",c.score,c.threshold]].map(([flag,label,v,t])=>`<div class="line"><div class="row"><strong>${label}</strong>${c.flags.includes(flag)?tag("Triggered","warn"):tag("Below cutoff")}</div><p>${v.toFixed(flag==="Anomaly"?4:2)} · Cutoff ${t.toFixed(flag==="Anomaly"?4:2)}</p></div>`).join("")}</section></div>
  <section class="card"><div class="row"><h3>Customer profile</h3>${ref(c.customer.id)}</div><div class="split"><div>${line("Business activity",c.customer.industry)}${line("Customer risk",c.customer.rating)}</div><div>${line("Account",c.account.id)}${line("KYC documents",c.kyc.documents)}</div></div>
  ${c.kyc.name!==c.customer.name?`<div class="note">KYC name conflict · ${esc(c.kyc.name)} ${ref(c.kyc.id)}</div>`:""}
  ${c.kyc.explanation?`<div class="note">${esc(c.kyc.explanation)}. Supporting documents remain unverified. ${ref(c.kyc.id)}</div>`:""}
  ${Object.values(c.evidence).filter(e=>e.source==="ownership").map(e=>`<div class="row line"><span>${e.record.owner} · ${e.record.percentage}% direct ownership</span>${ref(e.record.id)}</div>`).join("")}</section>
  <section class="card"><div class="row"><h3>Investigation priority</h3>${button("View report →","tab","Report","link")}</div><p>${esc(c.assessment)}</p><div class="note">${esc(c.recommendation)}</div></section>`;
}
function payments(c){
  const rows=Object.values(c.evidence).filter(e=>e.source==="payment").map(e=>e.record).sort((a,b)=>a.day.localeCompare(b.day)).filter(t=>!month||Number(t.day.slice(5,7))===Number(month));
  return `<section class="card"><div class="row"><h2>Outgoing payments</h2><select id="month" aria-label="Transaction month"><option value="">All months</option>${months.map((m,i)=>`<option value="${i+1}" ${+month===i+1?"selected":""}>${m} 2026</option>`).join("")}</select></div><div class="line">${rows.length} payments · ${usd(rows.reduce((n,t)=>n+t.cents,0),true)}</div>${table(["Record","Date","Payee","Channel","Amount"],rows.map(t=>[ref(t.id),t.day,t.payee,t.channel,usd(t.cents,true)]))}</section>
  <section class="card"><h3>Behavioral features</h3>${config.features.map((v,i)=>line(v,i<3?c.analysis.features[i].toFixed(2)+"×":pct(c.analysis.features[i]))).join("")}</section>`;
}
function findings(c){
  return c.findings.map(f=>`<section class="card"><div class="row"><h3>${f.id} · ${f.kind}</h3>${tag(f.status,f.status==="VERIFIED"?"ok":"warn")}</div><p style="font-size:15px;color:var(--ink)">${esc(f.text)}</p><p>${esc(f.method)}. ${esc(f.uncertainty)}</p><div class="actions line">${f.refs.map(ref).join("")}${f.contrary.length?"Conflicting record "+f.contrary.map(ref).join(""):""}</div></section>`).join("");
}
function reviewLog(events){
  return events.map(e=>`<div class="line"><div class="row"><strong>${esc(e.row[4])}</strong><small>${esc(e.row[1])}</small></div><p>${esc(e.row[5])} · ${esc(e.row[3])}</p><div class="note">${esc(e.row[6])}</div><small class="code">${esc(e.sha)}</small></div>`).join("")||"<p>No human decision recorded.</p>";
}
function report(c,events){
  return `<section class="card"><h2>Financial crime investigation report</h2><p>${c.case} · Synthetic data · Automated draft · Experimental model</p><div class="note">${esc(c.scope)} ${esc(c.assessment)}</div><div class="actions">${button("Export text","txt")}${button("Export JSON","json")}</div></section>${findings(c)}
  <section class="card"><h3>Regulatory context</h3><p>${c.regulatory}</p><br><h3>Recommended next steps</h3><p>${c.recommendation}</p></section><section class="card"><h3>Human review</h3>${reviewLog(events)}</section>`;
}
function models(){
  const m=meta.results;
  return `<div class="top"><h1>Model performance</h1><p>Experimental model · Synthetic labels · Customer-level split</p></div>
  <section class="card"><h2>Held-out evaluation</h2><p>${meta.split.test} customers · ${m["Isolation Forest"].tp+m["Isolation Forest"].fn} simulated positive scenarios</p><br>
  ${table(["Detector","Alerts","Precision","Recall","F1","ROC AUC","AP"],Object.entries(m).map(([name,v])=>[name,v.alerts,pct(v.precision),pct(v.recall),fixed(v.f1),fixed(v.roc_auc),fixed(v.pr_auc_ap)]))}
  <div class="note">Compared with the volume rule, Isolation Forest changed true positives by ${m["Isolation Forest"].tp-m["Volume rule"].tp} and false positives by ${m["Isolation Forest"].fp-m["Volume rule"].fp}. An anomaly score is not a probability of misconduct.</div>
  ${table(["Detector","True +","False +","True −","False −","FPR","FNR","P@20","R@20"],Object.entries(m).map(([name,v])=>[name,v.tp,v.fp,v.tn,v.fn,pct(v.fpr),pct(v.fnr),pct(v.precision_at_k),pct(v.recall_at_k)]))}</section>
  <section class="card"><h3>Experiment details</h3>${line("Model",meta.model+" · 100 trees") }${line("Fit time",(1000*meta.fit_seconds).toFixed(1)+" ms") }${line("Mean score time",meta.inference_ms.toFixed(3)+" ms per customer") }${line("Development / validation / test",Object.values(meta.split).join(" / "))}${line("Validation F1 cutoff",m["Isolation Forest"].threshold.toFixed(5))}<p>The queue contains development alerts only. The volume and statistical thresholds are fixed. Average precision (AP) uses stepwise integration. No human benchmark has been run.</p></section>`;
}
function audit(c,events){
  return `<div class="top"><h1>Audit trail</h1><p>${c.case} · ${esc(c.customer.name)}</p></div>
  <section class="card"><div class="row"><h3>Snapshot integrity</h3><span id="integrity">Checking…</span></div>
  ${line("Created in UTC",meta.created)}${line("Initial event",c.origin.action)}${line("Event ID",c.origin.event)}${line("Source records",Object.keys(c.evidence).length)}${line("Model",c.model)}
  <p>Dataset SHA-256</p><small class="code">${meta.version}</small><p>Forest SHA-256</p><small class="code">${meta.artifact}</small><p>Original report SHA-256</p><small class="code">${packets[index].sha}</small></section>
  <section class="card"><div class="row"><h3>Review journal</h3>${events.length?button("Export journal","journal"):""}</div>${reviewLog(events)}<p>${config.demo?"Demo decisions stay in this tab for the session.":"Decisions stay in this browser profile."} Export the journal before moving files or clearing storage. Local roles are simulated. Hashes can detect changes but cannot prove identity or prevent deletion.</p></section>`;
}
