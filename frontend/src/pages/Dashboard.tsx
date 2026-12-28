import {useEffect,useState} from "react";
import {api} from "../services/api";
import StatCard from "../components/StatCard";
import type {Workflow,Approval} from "../types";
export default function Dashboard(){
 const [workflows,setWorkflows]=useState<Workflow[]>([]),[approvals,setApprovals]=useState<Approval[]>([]);
 const [title,setTitle]=useState("Customer onboarding"),[description,setDescription]=useState("Onboard a new customer, create a CRM record and send a welcome email."),[message,setMessage]=useState("");
 async function refresh(){const [w,a]=await Promise.all([api.get("/api/v1/workflows"),api.get("/api/v1/approvals")]);setWorkflows(w.data);setApprovals(a.data);}
 useEffect(()=>{refresh().catch(()=>setMessage("Unable to load dashboard"));},[]);
 async function create(){try{const {data}=await api.post("/api/v1/workflows",{title,description});await api.post(`/api/v1/workflows/${data.id}/run`);setMessage("Workflow queued");await refresh();}catch(e:any){setMessage(e.response?.data?.detail||"Create failed");}}
 async function decide(id:string,approved:boolean){await api.post(`/api/v1/approvals/${id}/decision`,{approved});await refresh();}
 return <div className="content"><header><div><p className="eyebrow">WORKSPACE / OVERVIEW</p><h1>Operations dashboard</h1></div><button className="secondary" onClick={()=>refresh()}>Refresh</button></header>
 <div className="stats"><StatCard label="Total workflows" value={workflows.length}/><StatCard label="Pending approvals" value={approvals.length}/><StatCard label="Completed" value={workflows.filter(x=>x.status==="completed").length}/><StatCard label="Active" value={workflows.filter(x=>["queued","planning","running"].includes(x.status)).length}/></div>
 <div className="columns"><section className="panel"><h2>Create workflow</h2><label>Title</label><input value={title} onChange={e=>setTitle(e.target.value)}/><label>Business request</label><textarea rows={5} value={description} onChange={e=>setDescription(e.target.value)}/><button onClick={create}>Create and run →</button>{message&&<p className="muted">{message}</p>}<p className="muted">Demo mode uses mock tools; no external email or CRM actions are performed.</p></section>
 <section className="panel"><h2>Approval center</h2>{approvals.length===0?<p className="muted">No pending approvals.</p>:approvals.map(a=><div className="approval" key={a.id}><b>{a.payload.title}</b><p className="muted">{a.payload.tool}</p><button onClick={()=>decide(a.id,true)}>Approve</button> <button className="danger" onClick={()=>decide(a.id,false)}>Reject</button></div>)}</section></div>
 <section className="panel"><h2>Recent workflows</h2><table><thead><tr><th>Workflow</th><th>Status</th><th>ID</th></tr></thead><tbody>{workflows.map(w=><tr key={w.id}><td>{w.title}</td><td><span className="status">{w.status}</span></td><td>{w.id.slice(0,10)}…</td></tr>)}</tbody></table></section></div>;
}
