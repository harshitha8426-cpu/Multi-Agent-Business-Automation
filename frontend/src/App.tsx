import {useState} from "react";
import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";
export default function App(){
 const [authenticated,setAuthenticated]=useState(!!sessionStorage.getItem("access_token"));
 if(!authenticated)return <Login onLogin={()=>setAuthenticated(true)}/>;
 return <main className="shell"><aside><div className="brand">◈ FlowPilot</div><p className="muted">BUSINESS AUTOMATION</p><a className="active">Overview</a><button className="logout" onClick={()=>{sessionStorage.removeItem("access_token");setAuthenticated(false);}}>Sign out</button></aside><Dashboard/></main>;
}
