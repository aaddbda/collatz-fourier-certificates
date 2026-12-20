from pathlib import Path
import tempfile,sys,subprocess,shutil
base=Path(__file__).resolve().parent
def main(mode):
 if not __debug__ or mode not in ('quick','full'):raise ValueError(mode)
 with tempfile.TemporaryDirectory() as td:
  dst=Path(td);(dst/'work').mkdir()
  for p in base.iterdir():
   if p.name in ['ref','input']:shutil.copytree(p,dst/p.name)
   if p.suffix in ('.cpp','.py','.inc','.sh'):shutil.copy(p,dst)
  def run(cmd):subprocess.run(cmd.split(),cwd=dst,check=True)
  shutil.copy(base/'peak.tsv',dst)
  if mode=='full':
   run('bash generate.sh');run('bash convolution.sh');run('sha256sum -c ref/streams.sha256')
   run('python3 panel.py');run('python3 strata.py')
  else:
   for f in ('panel_sums.tsv','orders.tsv','strata.tsv'):shutil.copy(base/f,dst)
  for cmd in ('extract','study','fold','masks','quadratic','verify_peak','peak_spectral','ledger','energy','certify','diagnose','test45'):
   run('python3 '+cmd+'.py')
  for f in base.glob('*.tsv'):
   assert (dst/f.name).read_bytes()==f.read_bytes(),f
  print('PASS',mode,'byte-for-byte')
if __name__=='__main__':main(sys.argv[1])
