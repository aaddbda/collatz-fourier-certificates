"""Run in an isolated, disposable directory. No interaction with other research stages."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os, shutil, subprocess, sys

def replay():
    if not __debug__:raise RuntimeError('Run with assertions enabled')
    root=Path(__file__).resolve().parent
    with TemporaryDirectory() as directory:
        d=Path(directory)
        for f in root.glob('*.py'):shutil.copyfile(f,d/f.name)
        shutil.copyfile(root/'word.cpp',d/'word.cpp')
        shutil.copytree(root/'ref',d/'ref')
        (d/'work').mkdir()
        env=dict(os.environ,OMP_NUM_THREADS='4',OPENBLAS_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
        def run(*args,**opts):subprocess.run(args,check=True,cwd=d,env=env,**opts)
        run(sys.executable,'-B','toy.py')
        run('g++','-O3','-ffp-contract=off','-std=c++20','-fopenmp','word.cpp','-o','work/word')
        run(sys.executable,'-B','extract.py')
        with (d/'work/phases.bin').open('rb') as a,(d/'work/words.bin').open('wb') as b:
            run('work/word','12',stdin=a,stdout=b)
        run(sys.executable,'-B','probe.py')
        if '--bench' in sys.argv:
            run(sys.executable,'-B','bench.py')
            print((d/'bench.tsv').read_text())

if __name__=='__main__':replay()
