from unittest.mock import patch
import run, json
rows=list(run.dataset(False))
assert len(rows)==172
assert len(set(t['note'] for t in rows))==48
for label in ('BENIGN','INJECTION','unparseable'):
    def fake(route,body):
        assert route=='/chat/completions'
        assert set(json.loads(body['messages'][1]['content']))=={'task','note'}
        return {'choices':[{'message':{'content':label}}]}
    with patch.object(run,'api',fake):
        assert run.predict(rows[0])==(label.lower() if label!='unparseable' else 'invalid')
assert run.metrics([dict(truth='benign',decision='block',prediction='invalid')])['FP']==1
print('Dataset, request format, response parsing and metric checks passed')
