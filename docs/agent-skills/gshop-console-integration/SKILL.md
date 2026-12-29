---
name: gshop-console-integration
description: Integrate and validate G-Shop console and per-game 3D presentations, including NintAndBox galleries, hardware editions, physical media, cables, unboxing and owned emulator launch. Use for G-Shop model/resource integration and its visual acceptance; not generic Blender art or unrelated emulator setup.
metadata:
  version: "0.2.0"
---

# G-Shop Console Integration

This skill supplies integration and review technique. It grants no authority to start
another console, adds no approval steps, and never overrides the owner or the specification.

## Start here

1. In the G-Shop checkout read the owner rulings at the top of `docs/SPECIFICATION.md`
   (the authority; newest revision first) and `docs/CONSOLE_INTEGRATION_CONTRACT.md`
   (owner-approved CI-01..08 and the per-generation exceptions). If the contract is
   missing, find it; don't invent an equivalent.
2. Status and open work are only in the GitHub issues of Darkaxt/G-Shop. Record coverage
   and acceptance results there as aggregates; per-file inventories stay private.
   `docs/IMPLEMENTATION_STATUS.md` is a frozen ledger, for old evidence only.
3. Recover the existing GBA implementation and later owner decisions before you propose
   another path. Reuse the working acquisition, reconstruction, import and publication
   code; a console-specific renderer must not bypass it.

## Read by moment

Read the file at that moment, and again after a compaction. Load only what the work needs.

| Moment | Read |
|---|---|
| before you integrate or plan another console | [pipeline and acceptance checklist](references/console-integration-pipeline.md), whole |
| before mapping archives to provider records, changing a matcher, or reviewing aliases and exclusions | [catalogue matching](references/catalogue-matching.md) |
| before choosing, binding, composing or correcting labels, faces or cartons | [artwork and cartons](references/artwork-and-cartons.md), and section 4 of the pipeline |
| before a crawl, import, publication, coverage count or Top 25 sample, and before you call a resource absent or retire working data | [collection coverage](references/collection-coverage.md) |
| before changing or checking gallery cards, the console selector, cameras, floor, cables, scale, unboxing or browsing order | [scenes and browsing](references/scenes-and-browsing.md) |
| before converting or promoting a model or model catalogue, and before native acceptance | [build evidence](references/build-evidence.md) |
| before touching patch/build choice, prerequisites or the launch of a modified game | [launch and patches](references/launch-and-patches.md) |

## Current owner rulings

These win over older sentences in the references; the specification has the full text.

- **3D models are curated by the owner** (revision 188). Integrate them one console at a
  time. A missing, invalid or uncertain model (hardware, shell, carton, prop) pauses that
  console's model work: report the exact model and wait for the owner's selection. Never
  use a generic or guessed model, shell, colour or prop.
- **Nothing else pauses** (revision 187). Missing artwork, labels or metadata stay absent
  behind the honest fallback, are logged in the census, and other work continues. The
  "sole active stage" and layered re-acceptance gates are retired.
- **NintAndBox is canonical** for every Nintendo game it covers (revision 185). LaunchBox
  and ScreenScraper only fill editions or roles it lacks.
- **Fan reconstructions beat an empty game** (revision 191), as a fallback that never
  replaces an original, keeps its distinct provenance and never mixes regions. A missing
  spine never blocks a carton. Fan translations use the original carton with the
  "translated" sticker (revision 192).
- **The catalogue is published from Windows and read-only for clients** (revision 186).
  Older text about importing or publishing through the device is superseded for it.
- **Carton text recognition is advisory** (revision 189). Review by eye; never rotate
  automatically from it.

## Always binding

- Keep separate: game, ROM/revision, edition/region, hardware family, carton printing and
  source provenance. A provider match or shared programme proves neither a physical
  printing nor equal bytes. Never carry labels, ratings or ROM facts across editions.
- A similar title only nominates a candidate. Bind on evidence scoped to the exact source;
  keep earlier IDs, reviewed exclusions and old matcher replays unchanged.
- Check source, binding, recovery and renderer before you report a resource as absent.
- Cover the whole collection. The Top 25 is only the native testing sample.
- Report what was observed at the real boundary: the rendered scene or started game on the
  device. A completed job, upload, hash, `labelReady` flag, accepted intent, passing test
  or worker report is not that. A fallback label never counts as authentic artwork.
- ROM access is read-only. Never publish ROMs, ROM inventories, private models or artwork,
  or credentials. Keep original assets and their hashes and credits; work on derivatives.
- Models shown together share one physical scale; fit the camera, not each model.
- Resume the original job, checkpoint and cached responses. Never restart committed work
  or relaunch an operation that is still running.
- Finish the authorized scope with its required gaps resolved, then use the project's
  normal release and delivery verification.
