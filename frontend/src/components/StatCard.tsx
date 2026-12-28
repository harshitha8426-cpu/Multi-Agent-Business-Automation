export default function StatCard({label,value}:{label:string;value:number}) {
  return <article className="stat"><span>{label}</span><strong>{value}</strong></article>;
}
