# Reading kits from Wikipedia infoboxes

How La Liga 2026-27 was sourced; reuse for the next leagues.

1. Fetch every club's infobox in ONE request (Wikipedia rate-limits): `action=query&prop=revisions&rvsection=0&titles=A|B|…`.
2. Pull the `{{Football kit}}` params (`pattern_b1`, `body1`, `shorts1`, …) and render them all with ONE `action=parse&text=…` call.
3. Download the pattern images from upload.wikimedia.org slowly (≥2 s apart; on 429 wait and retry later — never change the user agent).
4. `analyze.py` composites base colour + pattern image per part and prints dominant colours and a stripe scan
   (`h-trans` high = vertical stripes, `v-trans` high = hoops). Check every kit by eye in the rendered page too.
5. Pattern images with low opacity and no base colour → the kit is not known; leave it out.
6. Kits with no images on Wikipedia → Footy Headlines or the club's own announcement.

`laliga-2026-27.py` is the resulting data writer (decisions per kit, sources, gaps).
