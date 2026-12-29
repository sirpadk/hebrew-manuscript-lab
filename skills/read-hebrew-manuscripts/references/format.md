# document.json
All positions are pixels in the photo named in `image.src`, from its top left corner.

```json
{
 "schema": 1,
 "id": "my-document",
 "title": "כותרת",
 "image": {"src": "documents/my-document/photo.png", "width": 2000, "height": 1500},
 "defaultBasis": "האותיות נראות בבירור",
 "lines": [
  {"n": 1, "y": [295, 278], "words": [
   {"id": "1.1", "text": "בראשית", "box": [1685, 262, 203, 62], "status": "sure", "meaning": "בהתחלה", "basis": ""}
  ]}
 ],
 "corrections": [{"at": "1.1", "before": "...", "after": "...", "why": "..."}]
}
```

- `id` of the document: the same as its folder. Only a-z, 0-9 and hyphens.
- `y`: the middle of the line at the right edge and at the left edge of the photo. They differ when the line slopes.
- `box`: `[left, top, width, height]`. Give all words of one hand about the same height.
- `draft` (optional, on a line without words): the words you see, right to left, for `boxes.py`.
- `status`: `sure`, `doubtful` or `unread`. An empty `basis` on a sure word shows `defaultBasis`.
- `"title": true` on a line written in large letters, `"otherHand": true` on a signature, stamp or another hand. The matrix does not learn from these lines.
- `lineHeight` (optional, on the document): word box height for the line strips. Default 62.

`letters.json`, optional and picked by hand: `[{"letter": "א", "word": "בראשית", "line": 1, "box": [x, y, w, h]}]`.

Generated files, do not edit: `documents/all.js`, `matches.json`, `matrix.png`, `overview.png`, `boxes.png`, `letters.png`, `lines/`.
