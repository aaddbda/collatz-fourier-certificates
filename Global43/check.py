from pathlib import Path
import tempfile,sys,shutil,subprocess
def main(mode):
 assert mode in ('quick','full','streams')
 base=Path(__file__).resolve().parent
 with tempfile.TemporaryDirectory() as temp:
  dst=Path(temp)
  for p in base.iterdir():
   if p.name in ('input','ref'):shutil.copytree(p,dst/p.name)
   if p.suffix in ('.py','.cpp','.sh') or p.name in ('kernels.tsv','primal.tsv','streams.sha256'):shutil.copy(p,dst)
  def run(cmd):subprocess.run(cmd.split(),check=True,cwd=dst)
  if mode=='quick':
   for p in base.glob('*.tsv'):
    if p.name.startswith('ledger') or p.name in ('rank.tsv','special.tsv','rebuilt.tsv'):shutil.copy(p,dst)
  else:
   if mode=='streams':(dst/'work').symlink_to(base/'work',target_is_directory=True)
   for n,s in [(12,22),(13,1),(13,22),(40,1)]:
    if mode=='full':run(f'bash generate.sh {n} {s}')
    run(f'python3 collect43.py {n} {s}')
    if n==12:run('python3 rebuild.py')
   run('sha256sum --quiet -c streams.sha256')
   run('python3 locate.py')
  for p in ('stats','certify','isolated','audit43'):
   run(f'python3 {p}.py'+(' streams' if mode!='quick' and p=='audit43' else ''))
  for p in base.glob('*.tsv'):assert (dst/p.name).read_bytes()==p.read_bytes(),p.name
 print('PASS',mode,'byte-for-byte')
if __name__=='__main__':main(sys.argv[1])
