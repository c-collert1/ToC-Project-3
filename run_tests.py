"""
This whole file was generated with Claude along with exhaustive test cases

NOTE:
Runs every tests/testN.scw through main.py and compares against the
hand-written prediction in tests/testN.expected (stdout) and the
'// EXIT: n' header in the .scw file.

    python run_tests.py          # table of PASS/FAIL, writes tests/RESULTS.md
    python run_tests.py -v       # also show predicted vs actual for failures

Exit codes (from main.py): 0 ok, 1 lexical, 2 syntax, 3 semantic/runtime, 4 file
"""
import glob
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CATEGORY = {0: "ok", 1: "lexical", 2: "syntax", 3: "runtime", 4: "file"}


def header(path):
    purpose, exit_code = "(empty file)", 0
    with open(path) as f:
        text = f.read()
    m = re.search(r"^// PURPOSE:\s*(.*)$", text, re.M)
    if m:
        purpose = m.group(1).strip()
    m = re.search(r"^// EXIT:\s*(\d+)\s*$", text, re.M)
    if m:
        exit_code = int(m.group(1))
    return purpose, exit_code


def main():
    verbose = "-v" in sys.argv
    files = sorted(glob.glob(os.path.join(HERE, "tests", "test*.scw")),
                   key=lambda p: int(re.search(r"test(\d+)\.scw", p).group(1)))
    rows, failed = [], 0

    for path in files:
        num = int(re.search(r"test(\d+)\.scw", path).group(1))
        purpose, want_code = header(path)
        with open(path.replace(".scw", ".expected")) as f:
            want_out = f.read().rstrip("\n")

        rel = os.path.join("tests", os.path.basename(path))
        proc = subprocess.run([sys.executable, "main.py", rel],
                              capture_output=True, text=True, cwd=HERE, timeout=30)
        got_out = proc.stdout.rstrip("\n")

        ok = (got_out == want_out and proc.returncode == want_code)
        failed += (not ok)
        rows.append((num, rel, purpose, want_code, want_out, proc.returncode, got_out, ok))
        print(f"{'PASS' if ok else 'FAIL'}  test{num:<3} [{CATEGORY.get(want_code)}] {purpose}")
        if not ok and verbose:
            print(f"   predicted (exit {want_code}):\n{want_out}\n   actual    (exit {proc.returncode}):\n{got_out}")
            if proc.stderr:
                print("   stderr:\n" + proc.stderr)

    print(f"\n{len(rows) - failed}/{len(rows)} tests passed")

    # report for the submission (purpose, input, predicted, actual, pass/fail)
    with open(os.path.join(HERE, "tests", "RESULTS.md"), "w") as f:
        f.write("# Mini-SCW test results\n\n")
        f.write(f"**{len(rows) - failed}/{len(rows)} passed.** Exit codes: 0 ok, 1 lexical, 2 syntax, 3 semantic/runtime.\n\n")
        for num, rel, purpose, wc, wo, gc, go, ok in rows:
            f.write(f"## Test {num}: {purpose}\n\n")
            f.write(f"- Input file: `{rel}`\n- Result: **{'PASS' if ok else 'FAIL'}**\n")
            f.write(f"- Predicted: exit {wc} ({CATEGORY.get(wc)})\n- Actual: exit {gc} ({CATEGORY.get(gc)})\n\n")
            f.write("Predicted output:\n```\n" + wo + "\n```\nActual output:\n```\n" + go + "\n```\n\n")

    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
