# Nereus LLC — redesign

A new design for nereusllc.com. The words are the original site's, unchanged; the layout and
stock photos are new. Kept from the original: the Nereus logo, its favicon and social-share image.

- Build: `python3 -I redesign/build.py` (writes `redesign/dist/`, which is what gets hosted).
  For a preview under a sub-path: `python3 -I redesign/build.py --base /nereusllc.com`.
- `redesign/kit/` is the shared page kit (header, footer, accessibility panel, styles) used by all the redesigned sites.
- Photos are free-licence Unsplash photos; `photo-credits.tsv` lists each one and its photographer.
- Contact is by email links (info@nereusllc.com, a.tsudikman@nereusllc.com), as on the original.
- The live site and DNS are unchanged. The exact copy stays on `main`.
