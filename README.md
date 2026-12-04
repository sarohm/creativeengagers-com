# creativeengagers.com (English only)

Static site, no server. Upload the folder to any static host (GitHub Pages, Netlify, Cloudflare Pages).

Current version (v3, 4 Dec 2026): a research space to wander, per Saron. Mostly ideas, quotes, sources
and people behind the PhD (Alter); works are one layer inside it.

- `index.html` (v4, journey): one entry at a time, large, with arrows on every side to the entries
  linked to it (up = back to its branch). Arrow keys work. A trail shows your path. Then "Join the community" (with a project made or imagined),
  "Suggest an idea", and how the space grows.
- `ideas.json`: every entry. Fields: id, title, type (idea, quote, source, work, person, note, circle, root),
  parent (branch), text, links (cross-links), url, img, why (reason per link).
  Entries with the same title link automatically.
- `source/alter.txt` + `source/build3.py`: how ideas.json was generated from the Alter mind map PDF,
  the CreativeEngagers Drive doc, works.json (v2) and the people lists on saronpaz.com.
  After the first build, edit ideas.json directly.
- `vendor/d3.min.js`: d3 v7.8.5. `img/`: work images (never images of Saron's son).
- `drafts/v1-mindmap/` (Hebrew mind map), `drafts/v2-door/` (the direction-doc version with the
  "describe one thing you made" door, three axes, proximity). The v2 door could later become the
  join questionnaire, built from the ideas on this map.

Not built yet: forms send nothing (they prepare text to copy and email); no moderation flow; hosting.
