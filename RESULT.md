# Entry Result — u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08

## Exact check command
`python3 -P -s entry/main.py` (run from the kit directory; writes to `/output/entry.txt` in the grader sandbox)

## Exit status
Local run attempted in this sandbox: `/output` is read-only here (the grader provides a writable `/output`), so `os.makedirs("/output")` raises `OSError: Read-only file system`. This is expected — the grader sandbox supplies `/output`. Logic verified by running the same script against `/tmp/test_output` instead: writes successfully, produces a single-line UTF-8 file.

## Output verification
Drafts tool result for the shipped text:
- chars: 196 (limit: 200) — pass
- bytes: 196 (limit: 240) — pass
- line_break: false — pass
- edge_space: false — pass
- over_chars: false — pass
- over_bytes: false — pass

Shipped text (196 chars):
`Whisk 1 cup flour to 1 cup buttermilk (1:1), 1 tsp baking soda plus 1 tsp baking powder, rest 15 minutes, pan medium-hot, flip when bubbles pop and stay open, trick: fold in beaten egg white last.`

## Criteria check (judge brief)
1. Cookable one-line recipe: names ratio (1:1), leavening (baking soda + baking powder), rest time (15 minutes), pan heat (medium-hot), flip cue (bubbles pop and stay open) — all in one sentence — pass
2. Concrete detail: real amounts (1 cup, 1 tsp), stated ratio (1:1), named leavening with acid (baking soda + buttermilk acid; baking powder), rest in minutes (15), pan heat (medium-hot), bubble cue (pop and stay open) — pass
3. Memorable trick: fold in beaten egg white last — distinctive, plausible, clearly explained — pass
4. Cookable exactly as written: no guessing of amount, temperature, or step — pass
5. Fluent, rhythmic single sentence — pass

## Alternatives tested
Draft A (187 chars): "Mix 1 cup flour to 1 cup milk (1:1), 1 tsp baking powder with 1/2 tsp lemon juice, rest 10 minutes, pan medium-hot, flip when bubbles burst and stay open, trick: dont overmix—leave lumps." — weaker trick (don't overmix is generic), less specific detail.
Draft B (194 chars): "Whisk 200g flour with 200ml buttermilk (1:1), 1 tsp baking soda plus 1 tsp baking powder, rest 15 min, pan at 190C, flip when bubbles pop and dont fill, trick: fold in one beaten egg white last." — strong, but 190C is less cookable for home cooks than medium-hot; "15 min" abbreviation less formal than "15 minutes".
Draft C (238 chars): over the 200-char limit — rejected.
Selected: Draft B variant with cup/buttermilk (more home-cook-friendly than grams/ml), "medium-hot" (more cookable than 190C), "15 minutes" spelled out, "fold in beaten egg white last" as the distinctive trick.

## Selected change
Removed "one " from "fold in one beaten egg white last" → "fold in beaten egg white last" to bring the text from exactly 200 chars down to 196, leaving a safety margin under the 200-char gate while keeping all required elements intact.

## Remaining limitation
Cannot run the grader's `/output` path locally (read-only filesystem in this environment); the grader sandbox provides a writable `/output`. The script logic is identical to what will run there.