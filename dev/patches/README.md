# dev/patches — historical development patches

These are the one-shot patch scripts that were used to develop T++'s
Tier-1 and Tier-2 C++ features. **They have all already been applied to
the source tree** and are kept only as an archaeological record of how
the code evolved.

Do **not** run them again — their assertions will fail (the code they
expect to find has already been replaced).

- `patchA*.py`, `patchB*.py`, `patchC*.py`, `patchD*.py` — classes,
  inheritance, vtables, constructors, member defer sites
- `patchT2A/B1/B2/C.py` — namespaces, templates, operator overloading
- `patchT2C1.py` — buggy attempt (never run)
- `patchT2C2.py` — abandoned approach (never run)

T++ modifications Copyright (c) 2026 Tauseef Ahmad Umar.
