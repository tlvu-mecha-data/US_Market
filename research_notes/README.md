# First-pass notes by other AIs

Updated: 2027-01-02. Everything here is **UNVERIFIED** and sets a reading order only. Finished research lives in `industries/`.

- `kimi/`: notes by Kimi K3.2 Flash, a rented AI reached through OpenRouter. One file per batch, newest batch last.
- `local_ai/`: the January 2027 test of an AI on the owner's PC, and the comparison with Claude. Stopped; Kimi replaced it.

## Running a Kimi batch

`tools/kimi_notes.py` chooses the small Watch companies closest to their buy price that have only a short write-up, sends Kimi
the newest annual and quarterly reports, checks every quote and figure against them, and ranks the group twice.

```
B=research_notes/kimi/<date>_batch<N>_small_watch
python3 tools/kimi_notes.py pick --count 25 --out $B
python3 tools/kimi_notes.py run $B --limit 1.50      # run again to retry what failed
python3 tools/kimi_notes.py rank $B --limit 1.50
# Claude spot-checks, writes the main points in $B/summary.md, then:
python3 tools/kimi_notes.py build $B                 # writes $B.md
```

The cloud environment needs openrouter.ai allowed and the key saved in its settings. Never put the key in this repo.

Kimi's ranking is more reliable than any single verdict. It doesn't read rivals' reports, proxy statements or news. It is not
tested on banks, insurers, property or foreign companies, so `pick` leaves them out.

The program was rebuilt on 2027-01-02, because the first version stayed on the owner's PC. Its instructions to Kimi are
therefore new, with the same headings; batches 1 and 2 used the first version.

First real run: batch 3, 2027-01-02, 25 companies for $1.34. Run about 8 companies at once; some answers take several minutes, so
a run can be stopped and started again. A call that is stopped midway still costs money that `batch.json` doesn't count: compare
`spent` with the usage on OpenRouter.

Batch 4, 2027-01-02: 49 of 50 companies for $2.59. `pick` counts only one share class, so check the market value of companies with
several (WMG, BELFA, EE were wrong); leave out lenders (PRG) with `--skip`.
