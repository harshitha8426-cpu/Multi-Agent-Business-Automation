import {useState} from "react";
import {api} from "../services/api";
export default function Login({onLogin}:{onLogin:()=>void}) {
 const [email,setEmail]=useState("demo@example.com"),[password,setPassword]=useState("Password123!"),[error,setError]=useState("");
 async function submit(register:boolean){try{const {data}=await api.post(register?"/api/v1/auth/register":"/api/v1/auth/login",{email,password});sessionStorage.setItem("access_token",data.access_token);onLogin();}catch(e:any){setError(e.response?.data?.detail||"Authentication failed");}}
 return <main className="login"><section className="panel"><p className="eyebrow">FLOWPILOT / WORKSPACE</p><h1>Business workflows,<br/>orchestrated.</h1><input value={email} onChange={e=>setEmail(e.target.value)} placeholder="Email"/><input type="password" value={password} onChange={e=>setPassword(e.target.value)} placeholder="Password"/><button onClick={()=>submit(false)}>Sign in</button><button className="secondary" onClick={()=>submit(true)}>Create account</button>{error&&<p className="error">{error}</p>}</section></main>;
}
