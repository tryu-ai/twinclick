# Reproduction and limits

## Viewer and geometry

Use a modern browser to open [index.html](index.html). Browser checks used Playwright 1.66.0 with an installed Chrome. Run these commands in a clean copy. The Python scoring and build commands only need the standard library.

```sh
python3 src/score.py --out score-check.json
python3 src/build.py --out replay-check.html
python3 tests/browser.py
```

The four phase plans and their local SHA-256 manifests are included. They document the workflow but are not an external preregistration. Compare [reference scores](results/score.json) with the regenerated values. The score command verifies image hashes, target geometry, prompt templates, expected condition × target coverage, rounded click bounds and the proper count of cases. The browser test visits all 32 local fixtures and all 60 ordered pairs of distinct conditions within a phase group, checking both panes and all 48 positions per pair in the viewer. No live credentials or desktop permissions are needed.

## Run the same visual policy

Use a machine supporting the original Apple Silicon MLX path. It will need space for a 4.43 GB weight file, the server environment and smaller files. No third-party packages, weights, personal files, desktop controller or robot are included. Review [upstream licensing and requirements](https://github.com/Steelman-Labs/dexter) before fetching. Model and code are separate. Never run an OS client for this test.

With Python 3.13, uv, git and a recent Hugging Face CLI, the following is an example in a disposable parent directory. Start in the TwinClick checkout. This is not needed to inspect the stored results. In this study, the input images are the exact JPEG bytes under scenes. Re-rendering HTML on a different machine can change antialiasing, fonts and hashes.

```sh
git clone https://github.com/Steelman-Labs/dexter.git ../tc-upstream
git -C ../tc-upstream checkout --detach 959f53a545d23359ad28ee374ba9b7fcd1718692
uv sync --directory ../tc-upstream/server --frozen --no-dev --python 3.13 --no-install-project
hf download SteelmanLabs/Dexter-1-0.8B --revision 145b45ae6225c1623f0da38c93705b7cb0a6a4c6 --local-dir ../tc-weights
mkdir ../tc-rerun
export PYTHONPATH="$PWD/../tc-upstream/server/src:$PWD/../tc-upstream/interfaces/src"
export HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 DISABLE_TELEMETRY=1 WANDB_MODE=disabled TOKENIZERS_PARALLELISM=false
export OMP_NUM_THREADS=2 MKL_NUM_THREADS=2
for name in run:traces replicate:replication probe:probe holdout:holdout; do
  ../tc-upstream/server/.venv/bin/python "src/${name%:*}.py" ../tc-weights "../tc-rerun/${name#*:}.jsonl"
done
python3 src/score.py --input ../tc-rerun --out ../tc-rerun/score.json
```

The original experiment fetched public files directly from the pinned repository, checked Git or LFS hashes, used the official server dependency lock and executed the runner in process with network-dependent model loading disabled. File creation is exclusive for new traces. Non-determinism and software or hardware differences are possible. Do not compare wall-time fields byte for byte.

## Exact test

- Each case begins with a new in-memory ConnectionState and a normalized center pointer. The policy is initialized once per phase. Fixed shuffled trial order within each phase. The same trial may share its screen or target geometry with other trials. No test-time human correction.
- The policy consumes a JPEG and the updated virtual cursor history. The screenshot is static. Model time is advanced by action row at 30 Hz. Each model call proposes four rows and each case stops after eight calls at most. Check the first proposed left press at threshold 0.5 against the half-open target bounds. Right or scroll action, early completion, impossibility or limit before left press count as misses. The label and frame are provided, the box is never passed as model input.
- Coordinates stored to two decimals. The scorer checks for possible boundary ambiguities. Rows are stored through the first press or stop. Playback interpolates time through recorded points. The cursor position at a stop is not necessarily a click.
- This virtual loop omits the native client, its queue schedule, transport lag, button release, subsequent state and the effects of clicking. It is simpler than the [official setup](https://steelmanlabs.com/blog/dexter-1-08b). Use it as an interface probe, not as a report of operating-system success.
- All targets are custom UI buttons with exact known bounds. The initial center lies within none of the 48 targets in each held-out condition. A selector with perfect knowledge of the document structure and an exact label could simply identify the appropriate box in these authored fixtures. The test measures first-press localization from rendered pixels and a text cue. The authored geometry is a scoring reference, not a competitor.
- There are four held-out layouts, from the same creator as the exploratory layouts. Fonts and button size vary by layout. Only the paired comparison of two different quoted labels on the very same bilingual image holds the screen pixels fixed. No attempt-length cap, threshold or stimulus was optimized on the last four layouts.

## Outputs

[Phase one](results/traces.jsonl) · [Phase two](results/replication.jsonl) · [Post-hoc probe](results/probe.jsonl) · [Held-out set](results/holdout.jsonl) · [Scoring](src/score.py).

Each UTF-8 JSONL row contains the scene ID, zero-based target index, language and prompt, stopping reason, chunks with timing, status and virtual coordinates, and the action point when applicable. The results directory contains all attempted cases, including misses. Synthetic screen design, code and reporting were AI-assisted. No human or company production data was used.
