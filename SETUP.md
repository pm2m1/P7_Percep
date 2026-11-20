# Setup: run the project on your laptop

Works on macOS (Intel or Apple Silicon) and Linux. Windows: use WSL (Ubuntu). Needs about 2 GB of disk and an internet connection
the first time.

## One-time setup (about 5–10 min)
```bash
git clone https://github.com/pm2m1/P7_Percep.git
cd P7_Percep
bash setup.sh
```
`setup.sh` does everything:
1. installs `uv` (Python and package manager) if you don't have it;
2. on Apple Silicon, installs Rosetta 2 if missing (the CBC solver inside PuLP is an Intel binary). It may ask for your Mac password;
3. creates `.venv` with Python 3.11 and the pinned packages in `requirements.txt`;
4. downloads the RL4AMOD simulator at the exact commit we used (`76bea1b`) into `third_party/RL4AMOD`;
5. writes `env.sh`, then runs `scripts/check_setup.py`.

It must end with:
```
SETUP OK: this machine reproduces the stored results.
```
That line means your laptop re-ran two stored experiment episodes (Brooklyn, surge, seed 1400: reactive baseline and our
planner), got the same profit and lost riders within 1%, the same gain of the planner over reactive within 10%, and
bit-identical results when the same episode is run twice.

### Why your numbers can differ slightly from the stored ones
The stored results were produced on an x86 Linux machine. On that machine every episode re-runs **exactly**. On another
CPU type (for example an Apple Silicon Mac) floating-point arithmetic differs in the last digits. The planner's linear
programs often have several equally good solutions, so a last-digit difference can pick a different one, and over 50
steps the episode drifts a little. Measured on Parth's M-series Mac (21 Nov 2026): reactive 0.002% off, planner 0.3% off
in profit ($76; the seed-to-seed spread is $715), and the planner's gain over reactive within 0.3% (profit) and 2.3%
(lost riders). Every conclusion is about averages over 10–50 seeds, so this does not change any result.

**Rule:** never mix episodes from different machines in one comparison. A new test runs all its policies on the same
machine, and its results are reported with the machine named in its plan.

## Every new terminal
```bash
cd P7_Percep        # the folder you cloned into
source env.sh
```

## Common commands
```bash
python -W ignore scripts/check_setup.py --quick          # re-check the setup (~2 min)

# one regime, a few seeds, two policies (Brooklyn, queue environment)
python -W ignore experiments/run_v8.py --policies configs/fix1r/fresh.json:reactive,final_qA \
  --scenarios surge --seeds 1400-1401 --queue-p 0.3 --jobs 2 --out my_runs/test_surge.csv

# same on Shenzhen (slower: ~5 s per step for the planner)
python -W ignore experiments/run_v8.py --city shenzhen_downtown_west --policies configs/shenzhen/sz.json:reactive,final_qA \
  --scenarios surge --seeds 1700-1700 --queue-p 0.3 --jobs 2 --out my_runs/sz_test.csv
```
Write your own runs to a new folder such as `my_runs/`, never into `raw_results/`.

## Raw data
`raw_results/` (140 MB of stored episodes) is not in Git. Get it from the GitHub Release `data-2026-11-20`
(or the team's shared .tar) and extract it into the repo root:
```bash
tar -xzf perceptron_p7_FINAL_2026-11-20.tar.gz ./raw_results
```
The analysis scripts (`experiments/analyze_*.py`) need it; the setup check does not.

## Rules
- Work on your own branch and merge through a pull request.
- Never edit anything in `decisions/`, or any file listed in a `decisions/*.sha256` file. Those hashes prove the pass/fail
  bars were fixed before the results existed. To change something, add a new file and log it in `logs/CHANGELOG.txt`.
- The `experiments/*_driver.sh` scripts record exactly how the stored runs were launched on the original machine
  (absolute paths). Don't edit them; run `experiments/run_v8.py` directly as above.

## Troubleshooting
| Problem | Fix |
|---|---|
| `uv: command not found` after setup | Open a new terminal, or run `export PATH="$HOME/.local/bin:$PATH"` |
| `Bad CPU type in executable` / PuLP solver error on a Mac | `softwareupdate --install-rosetta --agree-to-license`, then re-run `bash setup.sh` |
| `RL4AMOD_DIR ... not set` | `source env.sh` |
| Profit differs from stored by more than 0.01% | Send the full `check_setup.py` output to the team; don't use that machine for results |
