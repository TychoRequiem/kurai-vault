import json,sys
S=sys.argv[1]; J=json.load(open(S+'/float.json'))
for o in J[:int(sys.argv[2])]:
    print(o['n'],o['c'],o['s'],'gap',o['gap'],'->',o['to'],'above',o['above'],'|',';'.join(f"{k}#{v[0]}:{v[1:4]}" for k,v in list(o['ps'].items())[:3]))
