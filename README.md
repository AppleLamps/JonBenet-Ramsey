# JonBenét Ramsey case archive

Public copies of records, testimony and reporting concerning JonBenét Ramsey’s death in Boulder, Colorado, in December 1996. The folders separate sources by their origin and purpose. Inclusion does not authenticate a document or establish the truth of a statement.

## Independent review

The [first-pass manifest](07-Research-Notes/Manifests/review_scope.csv) selects 65 files from the first three collections. To give a researcher or AI just these documents, run the following from the repository root with Python 3.9 or later.

```sh
python first_pass.py --export ../ramsey-first-pass
```

The command verifies SHA-256 hashes and creates a new folder outside the repository. Use `python first_pass.py --list` to see the paths or `python first_pass.py` to check them without copying. For a separate first reading, give the reviewer only the export and keep a record of the initial findings before introducing the other collections.

| Collection | Contents | Files in first pass |
| --- | --- | ---: |
| [01 Primary evidence](01-Primary-Evidence/) | Autopsy, lab records, submitted photographs, ransom note images and 911 audio | 26 |
| [02 Police records](02-Police-Records/) | Officer reports, warrants, investigative interviews and police or prosecutor memoranda | 26 |
| [03 Sworn testimony](03-Sworn-Testimony/) | Trial testimony, depositions, scanned excerpts and alternate transcriptions | 13 |
| [04 Public interviews](04-Public-Interviews/) | Broadcast conversations, press conferences, public statements and edited excerpts | 0 |
| [05 Secondary reporting](05-Secondary-Reporting/) | Newspapers, CNN archive, published scene media and third-party compilations | 0 |
| [06 Theories and opinions](06-Theories-and-Opinions/) | Presentations, commentary, correspondence and narrative reconstructions | 0 |
| [07 Research notes](07-Research-Notes/) | Guides, indexes, acquisition records and a separate reference section for court filings and orders | 0 |

The first pass favors page images, recordings and full interview copies where available. It omits duplicate formats, alternate copies and search aids. Some transcripts are unofficial, some scans are partial and some reports summarize other sources. A witness’s theory remains an opinion even under oath. Distinguish what someone observed from what they were told, and check the surrounding question before relying on an answer.

## Finding a record

- [Browse all 66 December 14 entries by collection](07-Research-Notes/Source_Notes/2026-12-14_index.md). The index distinguishes archived copies from guides to external records.
- [John Fernie’s testimony, public interviews and correspondence](07-Research-Notes/Source_Notes/2026-12-14_Exa.md) links to the new records and related passages.
- [Couric interviews, depositions and Bode emails](07-Research-Notes/Source_Notes/2026-12-14_Firecrawl.md) provides links to 22 entries and individual interview passages.
- [Interview and court records guide](07-Research-Notes/Source_Notes/2026-12-14_sources.md) locates the witness lists, DA meeting summary and 911 correspondence.
- [Previous and current paths](07-Research-Notes/path_changes.csv) maps each relocated file. Earlier commit links still refer to the layout at that revision.
- [Research directory](07-Research-Notes/README.md) links to the guides, manifests and overlap checks.
- [Court filings and orders](07-Research-Notes/Reference/Court_Filings_and_Orders/) include civil complaints, rulings and the released grand jury pages. These documents are separate from depositions.

Files ending in `.pages.txt`, `.verified.txt` or `.printed-pages.txt` are search aids. Check disputed wording against the accompanying record. Several sources draw on the same interview, broadcast or investigation. Count the underlying observation once.
