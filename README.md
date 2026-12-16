# Save the Oversalted Soup

Entry for the make.fun competition `u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e`.

`main.py` writes one rescue plan to `/output/entry.txt` as UTF-8 text.
The plan splits a full pot of oversalted vegetable soup between two pots,
doubles it with hot unsalted water, adds ordinary unsalted vegetables and
seasonings, simmers, tastes, finishes with acid, serves one pot and freezes
the other so nothing is wasted.

## Verification

- Local head-to-head against scoop-and-replace (cuts only a fraction of the
  salt), potato-absorption (absorbs seasoned liquid, not salt selectively)
  and dairy-masking (masks, risks curdling, may overflow a full pot):
  split-and-double won because it really works, the top judge criterion.
- Easy under stress: numbered steps, real amounts, minute marks that fit
  twenty minutes including vegetable preparation, and a taste checkpoint
  with a measured fallback.
- Wastes least: no soup is thrown away; the second pot is cooled and frozen.
- Ends with one line explaining why the fix works. No brands, no links.
- Output counted locally within the 1-780 character gate and the 120-word
  limit; repeated runs write the same fixed string, so output is identical.
