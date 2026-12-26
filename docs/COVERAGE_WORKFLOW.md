# Artwork coverage workflow

How to raise and measure box/label coverage without repeating known mistakes. Tool
usage and environment variables are in [`scripts/README.md`](../scripts/README.md);
each `prepare_*_pack.py` documents its inputs in its header. Remaining gaps and
measured results are tracked in the coverage census issue, not here.

## Order of work

1. Take read-only copies of the store's `metadata.sqlite` and of the projection.
   Never open the live files while a tool writes: a reader's lock has failed
   hydration commits.
2. Build a pack with the matching `scripts/prepare_*_pack.py` (its `--preview`,
   where available, writes review images).
3. Review every borrowed or cut face by eye. Text recognition is only advisory.
4. Import (`tool/import_packs_test.dart`), then publish
   (`tool/publish_catalogue_test.dart`).
5. Only then run `scripts/coverage_census.py --json`: a role counts when the
   edition's own published folder ships the file, so an unpublished import
   measures as a gap. Compare with the previous census for newly opened gaps.
6. Post aggregates on the census issue. Per-archive lists stay private.

Run one tool at a time, with `--concurrency=1`, through the pipeline gate. If the
gate's wrapper is killed during a long job, the native run may continue: check its
log and process, then use the gate's `recover`. Don't start it again.

## Rules for the art

- The headline is the `official` class. English US/EU editions come first, GBA
  before NES.
- The app folds flat front, back and spine into the 3D carton. A missing spine is
  drawn plain and never blocks a carton.
- Reuse is limited to these cases, each recorded in the resource: fan covers,
  regional stand-ins, language-flag stickers, translation stickers and retail
  references for digital re-releases.
- Donors for a language-flag sticker must be official, English-region and tagged
  `En`. "Europe" folders often hold German, Dutch, French or Japanese prints that
  the automatic checks miss, and ScreenScraper sometimes groups a game with its
  sequel. Reject both in review.

## Traps

- **Solid-green backs.** ScreenScraper serves flat placeholder images as
  `box-2D-back`. The publisher and hydration treat flat faces as missing. A new
  importer must do the same, or coverage is overstated.
- **Pack format.** Packs must be stored ZIPs (`ZIP_STORED`), not compressed.
- **Unbound editions.** An archive with exactly one member catalogue edition needs
  no provider match: a pack can target that edition, and importing creates the
  binding.
- **"Missing local body" after a reference or sticker import.** The donor's image
  was trimmed from the store. Restore it from the donor's published folder and
  verify its SHA-256.
- **LaunchBox "Cart - Front"** is a photo of the whole cartridge, so the label has
  to be cut out. Landscape Famicom cartridges whose label shares the shell colour
  are rejected on purpose: looser limits produced strips of labels.
- **Disk System** archives live under the NES folder and are catalogued as `nes`.
  Their ScreenScraper checksums match there too.
- **The Cover Project's** site blocks plain HTTP clients. Read its pages in a
  browser; its image CDN is open.
- **GitHub CLI.** This repository is a fork. Always pass `-R` with this
  repository, or `gh` may post to the upstream project.
