# NGN-style questions (Next Generation NCLEX formats)

Optional extra questions in the NCLEX-RN formats. They live in their own list (`NGN` in questions.js), so the group
rooms and the classic multiple-choice / select-all bank never change. Study on my own and the Practice exam mix them
in only when the "NGN-style questions" switch is on. They count toward the same concepts (readiness) as the classic
questions for their lecture.

## Fact source (same rule as REFRESH.md)
`python3 src/tools/topic_ref.py <topic>` is the ONLY allowed fact source. Every fact in a scenario, finding, option,
answer or rationale must already be stated there. No outside facts, no invented lab ranges or doses. If it prints a
NOT TESTED list, write nothing on those items. Generic drug names only (the build adds the brand). No dosage math.
Client findings in a case must be ones the lecture ties to that condition (signs, labs, history, risk factors it
names). Plain vitals/ages/names you invent for realism are fine as long as the teaching point never depends on a
number the lecture didn't give.

## File: `src/ngn/<topic>.py`
```python
T = "e5hiv"
CASES = {
  "hiv_a": {"title": "Short case title", "tabs": [
     ["Nurses' notes", "0800: A 34-year-old client ... (2-5 sentences)"],
     ["Vital signs", "T 38.4 °C (101.1 °F) · HR 104 · RR 20 · BP 118/74 · SpO2 96% on room air"],
     ["Lab results", "CD4 count ... · Viral load ..."]]},
}
Q = [ ... dicts, in the order they should be shown ... ]
```
Every item: `type`, `c` (a concept key from that topic), `q` (the prompt), `r` (rationale: why the answer is right,
1-3 sentences). Optional `case` = a key in CASES (case items share the chart; list them in case order).

| type | fields | answer |
|---|---|---|
| `mc` | `opts`: list, `*` marks the 1 correct, every wrong one `text || why wrong` | exactly 1 correct |
| `sata` | same as mc; prompt ends with `Select all that apply.` | 2+ correct |
| `matrix` | `cols`: 2-3 column headers; `rows`: `[row text, correct column index, short why]` x 4-6 | one column per row |
| `cloze` | `text` with `{0}`, `{1}`... blanks; `opts`: one list per blank, `*` marks the correct, wrong ones `text || why` | 1 per blank |
| `order` | `items`: 4-6 steps in the CORRECT order (the site shuffles them) | exact order |
| `highlight` | `text`: a short passage (chart note or client statement); wrap selectable phrases in `[[...]]` and the correct ones in `[[*...]]`; 4-8 selectable, 2-4 correct | the `*` phrases |
| `bowtie` | `cond`: 4 options, 1 `*`; `act`: 5 options, 2 `*`; `mon`: 5 options, 2 `*` (wrong ones `|| why`) | 1 + 2 + 2 |

Case studies follow the clinical judgment steps, one item each, in order:
1. Recognize cues (highlight or matrix: which findings matter / need follow-up)
2. Analyze cues (matrix or cloze: link findings to the condition)
3. Prioritize hypotheses (cloze or mc: most likely problem / priority concern)
4. Generate solutions (sata or matrix: indicated vs not indicated)
5. Take action (order or mc: what first / sequence)
6. Evaluate outcomes (matrix or highlight: improved vs not improved / effective vs not)

## Per topic, write
- 1 case study (6 items, steps above) on one of the key (HI) concepts' situations.
- 1 bowtie.
- 1 standalone each of: matrix, cloze, order, highlight.
That is 11 items per topic (10 is fine if one standalone is dropped). Spread the standalone items over different concepts.

## Quality rules
- Exactly the answers the table says; distractors plausible and from the same lecture, never silly.
- Matrix rows and highlight phrases should be clear-cut from the lecture, not judgment calls.
- Order items only when the lecture gives (or clearly implies) a sequence/priority.
- Keep option lengths similar. New wording; never paste an existing stem.

## Build check
`OUT=$PWD/questions.js python3 src/gen_questions.py` validates every NGN item (shapes, counts, concepts, `||` reasons).
