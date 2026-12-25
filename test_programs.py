"""Run every shipped hole program and check its output."""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent
EXPECTED = {
    "hole01_fizzbuzz.py": "FizzBuzz",
    "hole02_fibonacci.py": "4181",
    "hole03_primes.py": "97",
    "hole04_factorials.py": "3628800",
    "hole05_collatz.py": "[0, 1, 7, 2, 5",
    "hole06_palindromes.py": "'level', 'radar', 'noon', 'kayak'",
    "hole07_caesar.py": "zlvs rshq jroi",
    "hole08_runlength.py": "2w3i3s3p1 2g1o3l1f",
    "hole09_vowels.py": "'e': 2",
    "hole10_triangular.py": "210",
}


def main() -> int:
    total = 0
    for name, needle in EXPECTED.items():
        path = ROOT / "programs" / name
        out = subprocess.run(
            [sys.executable, str(path)], capture_output=True, text=True, timeout=10
        )
        assert out.returncode == 0, (name, out.stderr)
        assert needle in out.stdout, (name, out.stdout[:200])
        size = path.stat().st_size
        total += size
        print(f"{name}: ok, {size} bytes")
    print(f"10/10 programs ok, {total} bytes total")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
