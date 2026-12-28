export type Workflow = {id:string; title:string; status:string; created_at?:string};
export type Approval = {id:string; workflow_id:string; task_id:string; payload:{title:string;tool:string};status:string};
