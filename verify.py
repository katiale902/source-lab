"""Run reference checks locally with Python 3.12 and Node.js 22."""
from pathlib import Path
import subprocess
import sys
import shutil

ROOT = Path(__file__).resolve().parent

def main():
    node = shutil.which('node')
    if not node:
        print('Node.js is required. Install Node.js 22 and retry.', file=sys.stderr)
        return 1
    checks = [
        ([node, '--test', 'labs/code-structure/parser.test.cjs'], ROOT),
        ([node, '--check', 'dashboard.js'], ROOT),
        ([node, '--test', 'labs/prompt-design/prompt.test.cjs'], ROOT),
        ([node, '--check', 'labs/prompt-design/lab.js'], ROOT),
        ([node, '--test', 'labs/agent-trust/policy.test.cjs'], ROOT),
        ([sys.executable, '-m', 'unittest', 'discover', '-s', '.', '-p', 'test_*.py', '-v'], ROOT / 'labs/receipt-investigation'),
        ([node, '--test', 'labs/responsive-prototype/prototype.test.cjs'], ROOT),
        ([node, '--test', 'cases/003-broken-checkout/tests/api.test.cjs'], ROOT),
        ([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests', '-v'], ROOT / 'cases/004-database-inconsistency'),
        ([sys.executable, '-m', 'unittest', 'discover', '-s', 'solution', '-v'], ROOT / 'cases/005-unauthorized-account-access'),
    ]
    failed = 0
    for command, cwd in checks:
        print(f'Checking {cwd.name}: {command[1:]}', flush=True)
        failed += subprocess.run(command, cwd=cwd, check=False).returncode != 0
    print(f'{len(checks)-failed}/{len(checks)} check groups passed.')
    return int(bool(failed))

if __name__ == '__main__':
    sys.exit(main())
