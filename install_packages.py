import subprocess, sys
cmd = [sys.executable, '-m', 'pip', 'install', '--upgrade', '--force-reinstall', '--only-binary=:all:', 'numpy==2.1.3', 'scipy==1.14.1', 'mlxtend==0.25.0']
print('Running:', ' '.join(cmd))
result = subprocess.run(cmd, capture_output=True, text=True)
print(result.stdout)
print(result.stderr, file=sys.stderr)
raise SystemExit(result.returncode)
