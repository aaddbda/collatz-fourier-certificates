from pathlib import Path
import tempfile,sys,subprocess,shutil
base=Path(__file__).resolve().parent
def main(mode):
 assert mode in ('quick','full')
 with tempfile.TemporaryDirectory() as td:
  dst=Path(td);(dst/'work').mkdir()
  for p in base.iterdir():
   if p.name in ['ref','input']:shutil.copytree(p,dst/p.name)
   if p.suffix in ('.cpp','.py','.inc','.sh','.sha256'):shutil.copy(p,dst)
  def run(cmd):subprocess.run(cmd.split(),cwd=dst,check=True)
  if mode=='full':
   run('bash generate.sh');run('bash convolution.sh')
   run('sha256sum -c streams.sha256')
   run('python3 average.py');run('python3 tests.py');run('python3 buckets.py')
   shutil.copy(dst/'ref/lags.cpp',dst/'lags.cpp')
   run('g++ -O3 -std=c++20 -fopenmp -DCOUNT=13 -DSTEP=1 lags.cpp -o work/legacy')
   with (dst/'work/old.bin').open('wb') as out:subprocess.run(['./legacy'],cwd=dst/'work',stdout=out,check=True)
   run('python3 audit.py work/old.bin')
  else:
   shutil.copy(dst/'ref/conv.bin',dst/'work/conv.bin')
   for name in ('class_sums','peak','cells64','cells256','conditioning'):shutil.copy(base/(name+'.tsv'),dst)
   run('python3 audit.py')
  run('python3 verify_peak.py');run('python3 coefficients.py')
  selected={'peakcheck.tsv','reconcile.tsv','convolution.tsv','truncation.tsv'}
  for f in base.glob('*.tsv'):
   if mode=='full' or f.name in selected:
    assert (dst/f.name).read_bytes()==f.read_bytes(),f
  print('PASS',mode,'byte-for-byte')
if __name__=='__main__':main(sys.argv[1])
