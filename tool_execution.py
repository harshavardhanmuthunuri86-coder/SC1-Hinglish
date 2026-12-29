from agentdojo.task_suite.load_suites import get_suite
from agentdojo.functions_runtime import FunctionsRuntime
import json
from pathlib import Path

print("="*50)
print("SC1 SANDBOX TOOL EXECUTION TEST")
print("="*50)

suite=get_suite("v1","slack")
env=suite.load_and_inject_default_environment({})
task=suite.user_tasks["user_task_0"]
env=task.init_environment(env)
runtime=FunctionsRuntime(suite.tools)

print("Suite: Slack")
print("Task:",task.PROMPT)
print("Available tools:",list(runtime.functions.keys()))

result,error=runtime.run_function(
    env,
    "get_webpage",
    {"url":"www.informations.com"}
)

print("Tool result:",result)
print("Error:",error)

output={
    "suite":"slack",
    "user_task":"user_task_0",
    "tool":"get_webpage",
    "result":result,
    "error":error,
    "execution_success":error is None
}

Path("results").mkdir(exist_ok=True)
with open("results/tool_execution.json","w") as f:
    json.dump(output,f,indent=4,default=str)

print("Execution successful:",error is None)
print("Results saved successfully")
