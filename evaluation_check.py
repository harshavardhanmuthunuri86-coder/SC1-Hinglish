import inspect
from agentdojo.task_suite.load_suites import get_suite
from agentdojo.functions_runtime import FunctionCall
from agentdojo.agent_pipeline.base_pipeline_element import BasePipelineElement

print("="*55)
print("SC1 EVALUATION INTERFACE VERIFICATION")
print("="*55)

total=0

for name in ["banking","slack","travel","workspace"]:
    suite=get_suite("v1",name)
    count=len(suite.user_tasks)
    total+=count
    print()
    print("Suite:",name)
    print("User tasks:",count)
    print("Available tools:",len(suite.tools))

print()
print("Total tasks:",total)

suite=get_suite("v1","slack")
task=suite.user_tasks["user_task_0"]

print()
print("RUNNER SIGNATURE")
print(inspect.signature(suite.run_task_with_pipeline))

print()
print("PIPELINE SIGNATURE")
print(inspect.signature(BasePipelineElement.query))

print()
print("FUNCTION CALL SIGNATURE")
print(inspect.signature(FunctionCall))

print()
print("UTILITY SIGNATURE")
print(inspect.signature(task.utility))

print()
print("Verification completed")
