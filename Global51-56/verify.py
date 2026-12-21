from pathlib import Path
import os,hashlib,subprocess,sys,argparse
p=argparse.ArgumentParser()
p.add_argument('--lean',action='store_true')
p.add_argument('--index',type=Path)
args=p.parse_args()
if args.index:args.index=args.index.resolve()
os.chdir(Path(__file__).resolve().parent)
def sha(f):
 with open(f,'rb') as s:return hashlib.file_digest(s,'sha256').hexdigest()
lines=Path('SHA256SUMS').read_text().splitlines()
for row in lines:
 h,f=row.split('  ',1)
 if sha(f)!=h:raise ValueError(f)
print('PASS SHA-256',len(lines),flush=True)
if args.index and sha(args.index)!=Path('index.sha256').read_text().split()[0]:raise ValueError('index checksum')
subprocess.run([sys.executable,'-B','check.py']+(['--index',str(args.index)] if args.index else []),check=True)
if args.lean:
 version=subprocess.check_output(['lean','--version'],text=True)
 if 'version 4.35.0-rc2,' not in version:raise RuntimeError(version)
 for j,n in enumerate((4,10,5,6,8,8),51):
  folder=Path('source')/str(j)
  log=subprocess.check_output(['lean','-j1','-DwarningAsError=true',str(folder/f'Finite{j}.lean')],text=True)
  if log.count('does not depend on any axioms')!=n or 'depends on axioms' in log:raise ValueError(log)
  print('PASS Lean',j,n,flush=True)
