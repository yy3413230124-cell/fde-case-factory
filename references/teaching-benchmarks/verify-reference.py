import csv, hashlib, json, pathlib, subprocess, tempfile
here=pathlib.Path(__file__).resolve().parent
for case in ('city','factory'):
 p=here/case
 m=json.loads((p/'provenance.json').read_text())
 for name,digest in m['fileSha256'].items():
  assert hashlib.sha256((p/name).read_bytes()).hexdigest()==digest, (case,name)
with tempfile.TemporaryDirectory() as temporary:
 d=pathlib.Path(temporary)
 for script in ('city/lab/cost-scan.mjs','factory/lab/shift-check.mjs'):
  r=subprocess.run(['node',str(here/script)],cwd=d,capture_output=True,text=True,check=True)
  print(script,r.stdout.strip())
 def read(n):
  with (d/n).open(encoding='utf-8-sig') as f:
   return list(csv.DictReader(f))
 s=read('shift-check.csv'); b=read('limits.csv')
 assert len(s)==180 and len(b)==12
 assert sum(x['只看阶段']=='允许' for x in s)==45
 assert sum(x['规则执行']=='允许' for x in s)==21
 assert all(x['规则执行']==x['完整预期'] for x in s)
 cityfiles=[p for p in d.glob('*.csv') if p.name not in ('shift-check.csv','limits.csv')]
 assert len(cityfiles)==1
 assert len(read(cityfiles[0].name))==101
 print('Verified both manifests; city 101 weight points; factory 180 cases + 12 bounds, 45 vs 21.')
