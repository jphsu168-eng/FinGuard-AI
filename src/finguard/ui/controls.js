"use strict";
const hex = bytes => Array.from(bytes, b=>b.toString(16).padStart(2,"0")).join("");
async function hash(s){
  return hex(new Uint8Array(await crypto.subtle.digest("SHA-256",new TextEncoder().encode(s))));
}
function check(ok,message){if(!ok) throw new Error(message)}
function fields(row,config,id,parent){
  check(Array.isArray(row) && row.length===9 && row.every(x=>typeof x==="string"),"Invalid journal entry.");
  const [uid,ts,alert,role,action,actor,note,confirmed,prev]=row;
  check(/^[a-f0-9]{32}$/.test(uid) && ts.endsWith("Z") && Number.isFinite(Date.parse(ts)),"Invalid event metadata.");
  check(prev===parent && alert===id,"The journal does not match this alert.");
  check(role===config.role && config.actions.includes(action) && confirmed==="Evidence reviewed","Reviewer confirmation required.");
  check(/^[A-Za-z][A-Za-z .'-]{1,39}$/.test(actor) && actor.trim().length>=2,"Use a reviewer alias of 2 to 40 letters.");
  check(/^[ -~]{12,1000}$/.test(note) && note.trim().length>=12,"Enter a single-line English rationale of 12 to 1,000 characters.");
}
async function verifyJournal(packet,events,config){
  check(await hash(packet.raw)===packet.sha,"Source integrity check failed.");
  const item=JSON.parse(packet.raw);
  let parent=packet.sha, final=false;
  const seen=new Set();
  check(Array.isArray(events) && events.length<=5000,"Invalid journal.");
  for(const e of events){
    check(!final,"A decision has already been recorded.");
    fields(e.row,config,item.id,parent);
    check(!seen.has(e.row[0]) && await hash(JSON.stringify(e.row))===e.sha,"Journal integrity check failed.");
    seen.add(e.row[0]); parent=e.sha; final=e.row[4]!=="Request evidence";
  }
  return {parent,final};
}
async function authorize(packet,events,config,role,action,alias,note,confirmed){
  const {parent,final}=await verifyJournal(packet,events,config);
  check(!final && events.length<5000,"This case is locked.");
  const row=[hex(crypto.getRandomValues(new Uint8Array(16))),new Date().toISOString(),
    JSON.parse(packet.raw).id,role,action,alias.trim(),note.trim(),confirmed===true?"Evidence reviewed":"",parent];
  fields(row,config,row[2],parent);
  return {row,sha:await hash(JSON.stringify(row))};
}
if(typeof module!=="undefined") module.exports={hash,authorize,verifyJournal};
