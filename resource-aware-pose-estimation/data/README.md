# Data access and provenance

The pilot exports are stored separately in the author's private research workspace. The public repository contains **aggregates only**, not original landmark coordinates, raw camera recordings, personal identifiers, or video/audio.

The [pilot summary](../results/pilot-summary.json) includes the original export filenames, SHA-256 checksums, and record counts. Checksums can verify the source versions used for analysis. No raw CSV is required to read the notebook. To reproduce the calculations with authorized access to the source files:

```sh
python analysis/summarize_pilot.py /path/to/private/exports > results/pilot-summary.json
```

Run from the project directory. The current script uses only Python's standard library and exact pilot filenames. Keep original exports immutable and avoid silently replacing them. A future release of de-identified research data requires review of consent, institutional requirements, collaborator permissions and venue policies. Motion coordinates can still be sensitive even without names.

The two camera-baseline files overlap: the earlier export is a prefix of the later six-run file. The analysis checks that relationship and counts six runs only. Other exports have different scopes; do not treat all frame-level records as independent participants.
