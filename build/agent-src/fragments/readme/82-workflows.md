## Workflows on request

When you ask for something that should run without you (nightly, from a message, or from a webhook such as a forge's tag event, which needs a Gateway the forge can reach), it sets up a Sophon workflow. It never uses one to split its own work.

- It lists your workflows first and changes a near match rather than adding a twin.
- It shows the graph as text before anything is saved: the trigger, each node and its type, and what it changes or sends. Anything that pushes, publishes, deploys or messages people follows only an approval step's "approved" edge; a rejection or timeout ends the run. Nodes run skills, prompts, code, HTTP calls, files and messages; no node runs an agent.
- It asks a "Workflow" question (Create and run once, Create only, Change something or Stop) that names what the trial run would touch. workflow.create and workflow.edit then raise a High-risk card each; workflow.list and workflow.describe raise none.
- Creating, changing or running a workflow needs the ManageWorkflows permission (the Operator or Admin role); without it the agent says so.
- It runs the new workflow with workflow.trigger only after "Create and run once", and reports the run. workflow.pause stops one that misbehaves; it deletes a workflow only when you ask.
- As a sub-agent it returns the graph as text and creates nothing.
