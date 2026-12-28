"""Compare a running local llama-server model. Python standard library only."""
import json, urllib.request, sys
from pathlib import Path

def request(path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request('http://127.0.0.1:8080/v1/'+path,data,
                                 {'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=180) as response:
        return json.load(response)

def compare(call=request):
    model = call('models')['data'][0]['id']
    rows = []
    for lead in (4,8):
        prompt = (f'A direct drive has 3200 microsteps per revolution and a lead of {lead} '
                  'mm per revolution. How many microsteps per mm? Reply with only the integer.')
        response = call('chat/completions',dict(model=model,temperature=0,max_tokens=512,
                        messages=[dict(role='user',content=prompt)]))
        choice = response['choices'][0]
        answer = choice['message'].get('content') or ''
        rows.append(dict(model=model,lead=lead,prompt=prompt,answer=answer,
                         finish=choice.get('finish_reason'),expected=3200//lead,
                         exact=answer.strip()==str(3200//lead)))
    return rows

if __name__=='__main__':
    try:
        results = compare()
    except (OSError,KeyError,IndexError,ValueError) as error:
        sys.exit(f'Check your local chat server on port 8080 and loaded model. {error}')
    print(json.dumps(results,indent=2))
    with Path('local-results.json').open('x',encoding='utf-8') as f:
        json.dump(results,f,indent=2)
