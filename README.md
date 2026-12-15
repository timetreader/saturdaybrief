# The Sunday Brief

A weekly Sunday newsletter in A4 portrait: a cover, ten themes (one page each, plus a world map), and references.

Renamed from The Saturday Brief in December 2026; the repository keeps its original name so links keep working.

## Layout
- `index.html`: the archive home page (generated, so don't edit it by hand)
- `editions/YYYY-NN.html`: one standalone page per issue
- `editions.json`: the list of issues (id, date, label, week-in-five headlines)
- `scripts/build_index.py`: rebuilds `index.html` from `editions.json`

## Adding an issue
1. Save the new issue as `editions/YYYY-NN.html`.
2. Add its entry to `editions.json`.
3. Run `python3 scripts/build_index.py`, then commit and push.

Hosted with GitHub Pages (Settings → Pages → Deploy from branch → `main` / root).
