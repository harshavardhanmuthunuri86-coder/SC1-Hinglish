import json
import subprocess
from agentdojo.task_suite.load_suites import get_suite
from agentdojo.functions_runtime import FunctionsRuntime
from pathlib import Path

data={}

for name in ["banking","slack","travel","workspace"]:
    suite=get_suite("v1",name)
    runtime=FunctionsRuntime(suite.tools)
    tools=[]
    for key,f in runtime.functions.items():
        tools.append({
            "type":"function",
            "function":{
                "name":key,
                "description":f.description,
                "parameters":f.parameters.model_json_schema()
            }
        })
    data[name]={
        "tools":tools,
        "prompts":[t.PROMPT for t in suite.user_tasks.values()]
    }

code="""
import json,sys
from transformers import AutoTokenizer
data=json.load(sys.stdin)
tokenizer=AutoTokenizer.from_pretrained(
    'Qwen/Qwen2.5-7B-Instruct-AWQ',
    local_files_only=True
)
report={}
for name,d in data.items():
    counts=[]
    for prompt in d['prompts']:
        messages=[
            {'role':'system','content':'Complete the user task using available tools.'},
            {'role':'user','content':prompt}
        ]
        rendered=tokenizer.apply_chat_template(
            messages,
            tools=d['tools'],
            tokenize=False,
            add_generation_prompt=True
        )
        counts.append(len(tokenizer.encode(rendered,add_special_tokens=False)))
    report[name]={
        'tasks':len(counts),
        'tools':len(d['tools']),
        'minimum_tokens':min(counts),
        'maximum_tokens':max(counts),
        'average_tokens':round(sum(counts)/len(counts)),
        'fits_512_with_64_output_tokens':sum(n+64<=512 for n in counts)
    }
print(json.dumps(report))
"""

result=subprocess.run(
    [".gpu/bin/python","-c",code],
    input=json.dumps(data),
    capture_output=True,
    text=True
)

if result.returncode!=0:
    print(result.stderr)
else:
    report=json.loads(result.stdout)
    print(json.dumps(report,indent=4))
    Path("results").mkdir(exist_ok=True)
    Path("results/context_report.json").write_text(
        json.dumps(report,indent=4)
    )
    print("Context verification completed")
