# Additive question updates — no edits to core website

## Owner workflow

1. Export a progress backup and keep a copy of the installed folder before any update.
2. Check **Sidebar → Content Manager** for installed pack IDs and the number of remaining slots. Each occupied slot is listed in `data/extensions/slot-NNN.js`; an empty slot registers `[]`. Give the creator the latest installed folder/register or the list of occupied slots. Do not create two separate updates for the same unused slot.
3. Extract the provided update ZIP into a temporary folder. It will contain the same relative folder paths as the website. Copy all of its contents into the folder containing `index.html`. Merge directories. The only existing file that may need replacing is the **specified empty** `data/extensions/slot-NNN.js`. New pack directories use globally unique names; new images must have unique file names or exactly match an existing asset.
4. Close and reopen the website (or hard refresh hosted pages) after copying all files. Content Manager shows the updated count. If any extension fails to load completely or duplicates a question ID, the loader rejects that complete pack, reports why and still loads all valid base/other extension packs.
5. Rollback: close the website, replace the slot with its original empty registration, and remove the new `data/packs/X...` directory. Keep image assets if any other pack refers to them. Past session records retain their IDs; restore the pack to view them again. No academic corrections are made by this addition flow.

Example update file tree (names are illustrative, not a shipped test pack):
```
<update ZIP contents>
  data/
    extensions/slot-001.js       # replace only when EMPTY
    packs/XBIO11-UNIQUEID/
      part-001.js                # new original question records
      part-002.js
      pack-info.json
  assets/questions/IMG-...svg    # if needed
  production/updates/XBIO11-UNIQUEID.txt
```

**No change to `index.html`, `app.js`, `questions.js`, CSS, previous data parts or previous catalog files.** One slot = one subject pack. The base 15 production packs are immutable. There are 32 preallocated slots; each holds any number of up to 500-question parts within loader limits (the included builder uses 250). Request more slots before reaching the limit. A file-only browser cannot automatically enumerate an arbitrary folder; the slot supplies the exact filenames and counts.

## Optional developer tools (Python 3.9+, standard library)

From the existing website directory, run:
```
python tools/verify-bank.py
python tools/make-update.py new-questions.json NEETScore_Update.zip
python tools/export-bank.py all-installed-questions.json
```

On Windows, `py -3` can be used in place of `python`. The verifier checks per-chunk SHA-256, original base record digest, unique IDs, option/answer structure, subject mapping and actual image files. The update maker automatically picks the first free slot, generates unique pack ID, rejects duplicated question or asset IDs, and packages only new paths. It does not install the update. Each source JSON is a list or object with `questions`; records use existing schema (see pack scripts and `pack-info.json`). New questions must be distinct IDs within their subject. For images, pass `--assets-dir path` or include `visualAssets` data. `visual` accepts `asset:IMG-...` for SVG or `assets/questions/IMG-....png` etc; use PNG/JPG/JPEG/WebP or safe SVG, only with verified rights. Copy/update scripts are executable code: install only packs from a trusted source. The validation is technical, not a scientific or licensing review. JSON audit export may be large and is not needed to run the site.

A later **academic correction** must be designed as a versioned correction/replacement release preserving ID history. Do not reuse an old ID in an additive update; duplicate IDs are rejected intentionally. A fresh question count does not imply academic approval.
