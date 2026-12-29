import csv
import json
from pathlib import Path
from agentdojo.task_suite.load_suites import get_suite

print("="*50)
print("SC1 AGENTDOJO SANDBOX VERIFICATION")
print("="*50)

with open("data/AgentDojo_97_Tasks.csv",encoding="utf-8-sig") as f:
    rows=list(csv.DictReader(f))

results={}
total=0

for name in ["banking","slack","travel","workspace"]:
    print(f"\\nChecking {name.upper()}...")
    try:
        suite=get_suite("v1",name)
        env=suite.load_and_inject_default_environment({})
        tasks=suite.user_tasks
        csv_rows=[r for r in rows if r["suite"]==name]
        matched=sum(
            r["user_task"] in tasks and
            r["user_prompt"].split()==tasks[r["user_task"]].PROMPT.split()
            for r in csv_rows
        )
        valid=(
            len(csv_rows)==len(tasks)==matched
            and len({r["user_task"] for r in csv_rows})==len(tasks)
        )
        print("Environment:",type(env).__name__)
        print("User tasks:",len(tasks))
        print("Verified prompts:",matched)
        print("Dataset valid:",valid)
        print("Sandbox initialized successfully")
        results[name]={
            "environment":type(env).__name__,
            "tasks":len(tasks),
            "verified":matched,
            "valid":valid
        }
        total+=len(tasks)
    except Exception as e:
        print("ERROR:",repr(e))
        results[name]={"error":repr(e)}

Path("results").mkdir(exist_ok=True)
with open("results/sandbox_status.json","w") as f:
    json.dump(results,f,indent=4)

print("\\n"+"="*50)
print("Total loaded tasks:",total)
print("Total CSV records:",len(rows))
print("All checks passed:",total==len(rows)==97 and all(
    x.get("valid",False) for x in results.values()
))
print("="*50)
