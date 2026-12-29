# Google Drive, metadata expansion, companions, save backups and managed ROM cache

Authoritative specification, revision 200, 2026-11-27.

Revision 200 (DENDY-WEAR-01), 2026-11-27, owner-approved: the private
'dendy-yellow' shell carries worn plastic. scripts/make_dendy_shell_wear.py
takes only the wear (scratches, scuffs, grime) from the cartridge textures of
"Dendy Junior" by otztava (Sketchfab, CC BY 4.0). On a clean panel of each
source cartridge, each channel is divided by its own heavy blur, and the result is
multiplied into the shell's yellow at the source scale. The front and back
halves use different source cartridges. build_nes_cartridge_models.py
--shell-wear projects them onto the shell parts, and model metadata carries
wearCredit. The textures are photo-derived, so they stay in the private model
store (never the repository or the APK). Without --shell-wear the build is
unchanged.

Revision 199 (DENDY-BOARD-01), 2026-11-27, after the owner's review of the Dendy
and Subor batch:
- The 'dendy-yellow' shell carries a modelled board, not a placeholder.
  scripts/dendy_pcb.py holds one measured layout of the DIP board in
  "Dendy cartridge PCBs.jpg" (Nzeemin, Wikimedia Commons, CC BY-SA 3.0), measured
  at its 2.54 mm finger pitch. It covers:
  - the 98.2 x 52.2 mm outline, with a 78 mm edge tab and side notches
  - 30 tin fingers on each face
  - HD74LS74AP, AX5904, DM74S133N, two unmarked DIP-16s and the B020A/B020B DIP-32 ROMs,
    with their pin counts and markings
  - the 104Z disc capacitor, two glass diodes and a banded resistor
  - the vias, the wide supply bands and the silkscreen
  Fine routing and the solder side are interpreted. The same layout renders the
  front and back artwork at any resolution (G-Shop uses 20 px/mm; no photo pixels)
  and drives the geometry in build_nes_cartridge_models.py
  (--pcb-textures): packages with three-part legs, back solder fillets, and leads
  bent into their holes. The board is detailed on both faces so it holds up
  behind a translucent shell and in close-up hardware scenes. Model metadata
  credits the photograph and states the limitations.
- The SB-225B joystick cords use a documented length instead of a short
  placeholder curve. No factory figure for the fixed SB-225B cord was found. The
  closest source is a replacement rectangular joystick for hardwired Subor
  consoles (internal 5-pin connector), listed at 115 cm; the uncertainty is
  +/-20 cm. Each cord leaves its case-side jack along the jack normal for 25 mm,
  then drops to the desk. Its slack is coiled in 2.75 stacked turns beside the pad,
  and it enters the pad's rear strain relief. The coil radius is solved so the
  tube centreline arc length is 115 cm. The cord is checked for clearance against
  both pads, the case and itself. scripts/build_subor_sb225b.py writes the
  receipts to OUT.cables.json, and the installed model.json carries them as
  sourceReference.cableReceipts.

Revision 198 (DENDY-JUNIOR-01), 2026-11-27: the NES console selector
offers a 'Dendy Junior' hardware variant (consoles/nes/variants/dendy-junior), the
Steepler-era Dendy Junior with an inserted cartridge. It is a private local import
prepared from otztava's worn Dendy Junior scene (Sketchfab, CC BY) by
scripts/extract_dendy_junior.py: the loose
cartridges, light gun, controllers and cables are removed and only parts lying within
the console's footprint are kept. Like the other variants it is visual only, with no
launch calibration, and is never shipped in the APK.
A 'Subor SB-225' variant (consoles/nes/variants/subor-sb225) reuses the same body:
the SB-225 is that top-loader in black plastic. scripts/make_subor_sb225_texture.py
recolours the albedo atlas (cream to black with grime inverted to scuffs, saturated
colours kept) and replaces the Dendy band with Subor's 'SUBOR SB-225 / VIDEO GAME
SYSTEM' marking, after the owner's SB-225 box photo.
A 'Subor SB-225B keyboard' variant (consoles/nes/variants/subor-sb225b) is an original
photo-proportioned reconstruction of the 'Сюбор: обучение в игре' 2-in-1 keyboard
computer from the Soviet Digital Electronics Museum photographs (n=227): 101 tapered
keycaps on one legend atlas (black Cyrillic, red Latin), the raised ledge with the
mascot, wordmark and 'RUSSIAN-ENGLISH COMPUTER LEARNING SET SB225-B' print, the slot
with its white flap and an inserted yellow learning cartridge, the indicator panel
and two cabled joysticks. scripts/make_subor_sb225b_textures.py redraws every print
with light wear (no photo pixels); scripts/build_subor_sb225b.py builds the scene.
Shells authored by scripts/build_nes_cartridge_models.py (including 'dendy-yellow')
now carry the same Explode/Assemble assembly inspection as the supplied reference
shells: covers apart, board lifted, 1.35 s, framed on the exploded envelope.

Owner ruling, revision 197 (DENDY-SHELL-01), 2026-11-27: a Russian (Dendy-era)
NES release (region Russia; not proto, beta, demo, sample or kiosk) uses the
'dendy-yellow' cartridge shell. That is G-Shop's own parametric model of the amber
60-pin Famicom-format cartridge, the format sold with Dendy consoles and shared by
Subor and other pirate cartridges. Its proportions, ribbing, corner hatching and
back panel follow owner-supplied photographs and reference models reviewed after
their rendering faults were corrected. The back panel is one printed texture
(scripts/make_dendy_back_panel.py): the generic bulleted care text moulded into
real shells, partly covered by Steepler's yellow warranty sticker. It is a flat
redraw, not a photograph. The shell is a private local import like the other NES
shells; the game's own label stays the replaceable front label.

Owner ruling, revision 196 (DENDY-LABEL-01), 2026-11-27: a Russian (Dendy-era)
NES game with no licensed counterpart (so no official box or label to reuse) gets a
cartridge label in the cheap Dendy style: an illustration repainted from the game's
own title screen with its title lettering, the Dendy logo bottom-left and the thin
printed outline real Dendy labels carry. Variants of one game share a label. A real
label known only from a photo may be redrawn (Subor Learning Computer V1.0). When
an image cannot be generated (a content refusal), the official predecessor's label
is retitled with a pasted-on name, as pirate labels were (DuckTales III from the
DuckTales 2 Famicom label). G-Shop's own labels are never presented as scans: a
generated or redrawn label is `sourceId: gshop` with `reconstruction:
generatedLabel` (the two always go together); a retitled official label keeps the
donor's provenance with `reconstruction: composite`. All carry `overlay:
dendySticker`. Subor keyboard cartridges are treated as Dendy cartridges. Packs:
`scripts/prepare_dendy_labels.py`.

Owner ruling, revision 195 (DENDY-STICKER-01), 2026-11-27: a Russian (Dendy-era)
NES release with no box of its own shows the official reference release's carton
and cartridge label, with a sticker derived from the Dendy elephant logo on the
front (bottom-left, as on Dendy boxes), like the translation sticker. The donor is
the original licensed NES release with the identical title (or a curated Russian
retitle), preferring Japan, then USA, World, Europe; re-releases and unlicensed
builds never donate. A game never released on the NES may take a curated scan of
its official release on its original platform. Provenance stays the donor's; the
front adds `overlay: dendySticker`. A release that already has its own box (for
example Lines) keeps it. Packs: `scripts/prepare_dendy_pack.py`.

Revision 194, 2026-11-26, extending LAUNCHBOX-LABEL-CUT-01 to Disk System: an
opaque LaunchBox disk scan is a close-up of the label above the embossed plastic
(or the bare label). The plastic is the bottom band when most of it is one colour;
the label is the run of rows above it that differ from that colour, extended to the
top edge for the header strip printed in the disk colour. Otherwise the cartridge
rule applies. Rejections are reported as before.

Revision 193 (LAUNCHBOX-LABEL-CUT-01), 2026-11-26, applying the best-effort rulings
above: an uncovered NES/GBA edition whose title has a unique LaunchBox match
(canonical title or LaunchBox's declared alias) takes its front, back and spine from
one LaunchBox region that fits the archive's region, never mixing printings. Its
cartridge label (`support-texture`) is cut from a LaunchBox "Cart - Front" scan of a
fitting region: the largest area differing from the plastic colour, with the cut
rectangle kept as `panel`. Cuts of implausible size or shape, reaching the
cartridge sides or mostly plastic-coloured are rejected and reported, not guessed.
An archive with no store binding takes the single member catalogue edition of its
Drive file; the import creates the binding. Translations keep the sticker rule.
Packs: `scripts/prepare_launchbox_pack.py`.

Owner ruling, revision 192 (TRANSLATION-STICKER-01), 2026-11-26: a fan translation
shows its original game's carton with a "translated" sticker on the front, in the
shape of the Nintendo oval (an own drawing, not the trademark). A translation
archive takes the carton of the original archive whose name is identical once the
bracketed tags are removed; retitled translations are not guessed. Each resource
keeps the original's provenance (sourceId, URL, digest, any fanCover
reconstruction); the front adds `overlay: translationSticker` (revision 195 adds
`dendySticker`). Packs: `scripts/prepare_translation_pack.py`. The owner also delegated any
UI change that better separates official ROMs from fan work; backend comes first.

Owner ruling, revision 191 (FAN-COVERS-01), 2026-11-26: "surely you will agree
that a fan reconstruction is better than an empty game?" Fan-made covers, such as
The Cover Project's Universal Game Case wraps, are an accepted carton source for
editions with no original front/back scan from NintAndBox, LaunchBox or
ScreenScraper. They never replace an original. Each resource keeps
`sourceId: thecoverproject` and `reconstruction: fanCover`, so the category stays
distinct from original artwork (the existing rule below). Covers are matched by
exact normalized title, and region is never mixed: NTSC wraps serve USA/World
editions, PAL wraps Europe and NTSC-J wraps Japan. This restates the 2026-10-17
and 2026-10-22 best-effort box rulings; no stage or acceptance criterion changes.

Owner rulings, revision 190 (COVERAGE-FACTS-01), 2026-11-24, closing issue #3
and the digital re-release question:
- e-Reader cards and Multiboot entries need no physical-resource set. Owner: "I
  just want some wiki like information about an element. The usual 'did you
  know...' related to the object in question. It doesn't need to be anything
  profound". Such an entry counts as covered once it has at least one short
  per-entry fact, shown in the existing idle "Did you know?" rotation.
- Digital re-releases (Virtual Console, Advance Collection, Nintendo Switch
  Online and similar) show the original retail carton labelled as a reference,
  the same treatment as editions whose region is unknown, plus a fact saying they
  are special versions published on platform X in year Y and whether, and how,
  they differ from the original.
- Facts are public game data published in the Drive catalogue from Windows like
  any other metadata. Each fact is taken from a public source recorded with it;
  an entry without a sourced fact stays uncovered rather than receiving a
  generic or invented one.
Census correction in the same revision (an engineering fix, not an owner rule):
a carton counts when the six outer-box faces or the flat front/back/spine set
(`box-2D`, `box-2D-back`, `box-2D-side`) have image bodies, because the app's
box renderer folds the flat set into the 3D carton. The earlier six-face-only
census rule was stricter than the app and is withdrawn.

Owner correction, revision 189 (CARTON-OCR-ADVISORY-01), 2026-11-24, amending
the 2026-10-22 conversion-validation correction: carton text OCR is a quick check
that flags a carton for a visual look, nothing more. "It shouldn't mandate anything
else." Conversion always writes the normal `model.json`; OCR, when run, records
`cartonTextOrientation.status` (`verified`, `review-required` or `ocr-failed`)
and prints a review suggestion. No pending manifests, review receipts, extra OCR
products or OS language packs are required; an agent may simply inspect the
assembled panels. Never auto-rotate from OCR.

Owner correction, revision 188 (MODEL-CURATION-01), 2026-11-24, narrowing
revision 187: G-Shop is a retro museum, so every 3D model (console hardware,
cartridge/media shells, cartons and other props) is selected carefully by the
owner. Models are found through web research and then fixed or derived. For this
3D-model work only:
- New models are integrated one console at a time. Finish and accept one
  console's model set before opening the next console's model work.
- A missing, invalid or uncertain 3D model pauses that console's model
  integration. Report the exact model and the blocked criterion and wait for the
  owner's selection. Never substitute a generic, guessed or unreviewed model.
Everything else follows revision 187 unchanged and proceeds independently: the
catalogue and artwork/metadata coverage, the UI, saves, caching and the
Windows tooling. Missing artwork or metadata stays absent behind the honest
fallback without pausing anything.

QA process correction, revision 187 (PROCESS-SIMPLIFY-01), 2026-11-24, applying the
owner's instruction to remove agent-invented overhead. Each rule below was traced
and has no owner statement behind it:
- Stage serialization ("sole ACTIVE stage", "do not open a second front") is
  retired. Owner-authorized work items proceed independently, tracked as GitHub
  issues in Darkaxt/G-Shop. Resource limits (one test workload at a time) stay.
- A missing, invalid or unbound resource no longer pauses integration or requires
  an owner sign-off. It stays absent behind the honest fallback, is logged in the
  coverage census, and work continues toward the owner's 80 percent coverage
  direction (2026-10-23). Never substitute a guessed resource.
- Visual acceptance is one owner look per visible change, against the owner's
  concrete criteria. Layered census/sample/re-acceptance gates are retired.
- Private models and cartons follow CATALOGUE-READONLY-01: Windows publishes them
  to the read-only catalogue (verified by hash) or bundles them in the private
  APK. The on-device private-model import, its staging cohorts and its receipts
  are superseded. Private delivery (owner, 2026-10-14) is unchanged.
Owner-sourced rules stay: read-only ROM access, save-only writes, private delivery
of extracted assets, NintAndBox canonical source, matching and identity integrity.

Owner architecture correction, revision 186 (CATALOGUE-READONLY-01), 2026-11-24:
the Google Drive metadata tree is the **shop catalogue**, published centrally from
Windows. G-Shop clients only read it. Windows tooling (acquisition, matching, pack
preparation and publication) writes the normalized `console/game-name/resource`
tree directly, including through the Google Drive for desktop unit H:. The app
reads it with its existing read-only Drive access and trusts a resource because
its SHA-256 and size match the catalogue record, not because the app created it.
Clients must not upload, import or republish catalogue metadata or artwork; the
on-device "Import prepared resources" lane and per-game client publication are
superseded for the catalogue. Only user-owned data (save backups, SAVE-01, and
settings/config) keeps protected, app-owned writes. Integrity, identity, edition
and role rules are unchanged. This supersedes the app-ownership requirement on
catalogue objects (`isAppAuthorized`/`rshopMetadata` app properties) and every
plan step that routes catalogue publication through Thor.

Owner source authority, revision 185 (SOURCE-CANONICAL-01), 2026-11-24: the
NintAndBox library at `E:/R-Shop Reference Assets/NintAndBox` (2026-03 archive,
its extracted scans and the converted 3D-Boxes) is the **canonical** packaging/
artwork source for every Nintendo game it covers. LaunchBox and ScreenScraper are
fallbacks only, for games, editions or roles NintAndBox does not cover. A provider
image must not replace an available NintAndBox resource for the same edition and
role on quality or dimension grounds; matching, identity and integrity rules
still apply to the NintAndBox resource itself. When both fallbacks are used, the
existing per-role LaunchBox/ScreenScraper comparison continues. This restates the
2026-10-18 consolidated order as a standing rule; the lower-resolution public .es
previews remain part of the NintAndBox source (assistant interpretation). No
stage, release gate or acceptance criterion changes.

Owner-authorized selector correction, revision 184 (SELECTOR-CAMERA-01): apply
one consistent lower console-selector camera angle across all installed model
compositions, including GBA, Game & Watch, NES and SNES. Use 30 degrees downward
from the common support plane as the shared default; collection classification
must not silently select a steeper camera. Retain physical scale, upright-axis
rotation, projected floor and reserved margins. Preserve explicit inspection and
per-game launch cameras. Correct the SNES cable's connector-side hairpin using
the measured attachment-ring plane and a straight outgoing lead before its slack.
Keep both SNES controllers grounded and route slack beside them, clear of their
own and neighboring controller bodies. Use actual transformed mesh vertices for
placement/calibration and surface checks for cable clearance; allow contact only
at the measured strain-relief attachment.
Verify every installed composition in actual native front/rotated views, with
framing/content integrity, lifecycle and Reduced Motion regression checks. Update
the integration skill/contract with the shared policy and all-model review gate.
Deliver a verified signed private APK/resource update; preserve unrelated dirty
baseline and source assets. S26 remains the sole ACTIVE stage and mapping paused.

Owner-authorized SNES selector step, revision 183 (SNES-OVERVIEW-01): prepare
the supplied SNES-console-showcase.glb as the large rotating lower-screen preview
for the SNES console section and integrate/verify it in the APK. Preserve its US
and PAL bodies, controllers and game props. Apply CI-03's shared physical scale,
grounding, shallow arc, controller/cable placement, fading floor and 10–15% edge
margins. Hide the source staging plinths and tiny edition text in the derivative;
retain the original source unchanged. Apply the owner's clarified visual
criteria: natural asymmetric continuous cable bends without right-angle joins
or regular circular coils, and floor lighting
projected onto the same ground plane/camera as the consoles (not a detached
screen-space spot). These are selector acceptance requirements.
Use bounded geometry/textures and retain
per-part source/creator/hash provenance through the normal private model import.
Private models/artwork must not be bundled in a public APK or repository.
Verify production loading/content integrity, the real console-selection preview,
visible floor/framing, rotation/Reduced Motion and route/lifecycle cleanup while
preserving existing previews and app data. This is a complete bounded selector
feature, not acceptance of all SNES resources. The owner explicitly places the
full per-game cartridge/unboxing/insertion/power-up pipeline at the last SNES
step; do not implement it in this step or count it as selector acceptance.
The mapping round stays paused. S26 remains the sole ACTIVE implementation stage.

CATALOGUE-ALL conversion review, revision 182: documented NES pirate cartridge
conversions may reference the original FDS programme through exact-source,
hash-evidenced reviews. Preserve the NES library/cartridge owner, pirate publisher,
source path and revision; retain actual FDS provider fields. This does not establish
equal ROM bytes, disk packaging, cartridge resources or emulator compatibility.
No unrestricted NES-to-FDS fallback or replacement of a native provider is allowed.
Verify current and immutable prior mapping consumers and normal owner promotion.

Owner persistent mapping objective, 2026-10-29 (CATALOGUE-ALL, S26): continue
towards total ROM resolution until the remaining sources cannot be resolved even
with manual linking. A completed improvement round is not an exhaustion finding.
Review every remaining provider/source outcome using retained local evidence,
targeted provider records and supported manual links; retain exact reviewed reasons
for genuine residuals. Keep the complete denominator and both providers visible.
Do not stop merely because another broad heuristic yields few new matches.

Owner residual diagnosis correction, 2026-10-28 (CATALOGUE-ALL, S26): do not
stop at an unresolved census. Independently inspect representative failures from
each material source/provider cause, establish their actual root causes, and
apply reusable fixes plus evidence-supported scoped decisions across affected
sources. Keep the local-first order, then use targeted provider evidence for
gaps not answered locally. Preserve prior proved assignments and exclusions;
verify the full normal consumer after integrated repairs. An untested "no exact
local title" result is a diagnostic state, not an established reason a game
cannot map. Record genuine card/component identity limits separately from
full-game identities without deleting them from the denominator.

Owner dual-provider mapping continuation, 2026-10-28 (CATALOGUE-ALL, S26):
reconcile all current H: ROM filenames, including G&W/NES/GBA, against both
LaunchBox and ScreenScraper. Work local first: reuse hash-verified full indexes,
saved responses and reviewed source decisions before any new remote lookup.
Report each provider independently, both/either/neither and exact residual
reasons; a one-provider binding does not satisfy a both-provider claim. Apply
substantiated reusable repairs and scoped manual decisions, preserve existing
edition exclusions and prior assignments, and verify the complete normal mapping
consumer. No ROM bodies, artwork downloads, Thor work or APK installation are
required for this filename/provider mapping outcome. Keep private datasets on D:
and disposable scripts in exact E: task scratch; publish no private inventory.

Storage continuation, 2026-10-28 (S26, existing cleanup authority): finish the
76-package retention review without treating an uncovered image as a reason to
keep an entire obsolete import wrapper. Retain useful uncovered source artwork
and its original per-game/provider/edition provenance as deduplicated validation
inputs/records on D:, reusing verified existing raw inputs rather than copying
their bytes again, with a verified member-level reconstruction ledger; preserve
existing current packages and originals. Remove obsolete wrappers only after
every original member is verified in the retained current packages or compact
project dataset, and the transactional helper accepts the exact deletion set.
Verify the D: catalogue consumer and retained inputs after cleanup. This is
storage maintenance, not artwork curation, publication or native acceptance.
Use E: task scratch by default; sustained/small-file I/O workloads and current
project data belong on D:, and no-longer-needed D: scratch is cleaned promptly.
G: long-term archives require a defined retention purpose and verified migration;
the storage hierarchy alone does not authorize moving existing bound paths.

Owner storage/lifecycle direction, 2026-10-25: H: holds curated final data,
E: holds temporary processing, D: holds project data, and Thor is the validation
endpoint. Retire generated data when it no longer has value; exact whole-file
duplicates are not the only eligible class. Confirm active consumers, retained
unique assets and current recovery prerequisites before removing superseded
working generations. Keep compact project provenance on D: rather than retaining
every generated package. Publish curated resources to the existing H: lane only
after its normal acceptance checks. Existing working checkout paths remain stable;
this instruction does not require incidental repository relocation.

Owner reference-storage cleanup, 2026-10-25: trim redundant/generated files in
`E:/R-Shop Reference Assets`. Preserve original scans/archives, unique models,
active inputs and provenance. Remove reviewed redundant or obsolete generated
data through the installed transactional cleanup helper; retain current required
copies and an exact removed/retained ledger. This maintenance does not authorize
SSD TRIM, reformatting, artwork removal by age, or broad source retirement.

Owner residual-resolution direction, 2026-10-25 (CATALOGUE-ALL): work through all
3,118 remaining r8 sources, using reviewed manual mappings when needed. Delegate
one bounded data-resolution cohort to a same-model Low-effort agent; retain main
ownership of integration and full-census verification. Use retained full provider
indexes and available public identity evidence. Apply every substantiated match;
retain exact per-source evidence for genuinely absent/conflicting entries rather
than inventing provider IDs. Preserve proven earlier assignments and source
membership; record any newly evidenced refinement from a broad series record to
its exact regional/episode identity, retaining the original immutable delivery.
This continues sole ACTIVE S26, without Thor, APK work or artwork acquisition.

Owner matching correction, 2026-10-25 (CATALOGUE-ALL): resolve the identified
119 spacing/typography cases, 20 provider-ID conflicts and the Metal Gear Solid
3D title-order alias using the available source/index and regional/revision
evidence. Record reusable scoped decisions and apply them through the verified
mapping consumer; enumeration is not completion. Preserve source membership,
different games/sequels and prior immutable deliveries. Escalate evidence gathering
for actual identity conflicts rather than treating obvious title variants as
missing resources. This remains within sole ACTIVE S26 and needs no device.

Owner priority correction, 2026-10-25 (CATALOGUE-ALL): continue the Windows
filename/provider-index mapping now, without making Thor, APK installation or
the independently running publication pass a prerequisite. Prepare working
source-bound catalogue mappings for
the remaining supported consoles. Missing 3D consoles, boxes or cartridges do
not block this mapping-only outcome. Inventory actual H: source filenames, reuse
the public provider indexes and E: cache, and retain exact source/edition and
provider platform/ID provenance, reviewed manual aliases and explicit unresolved
conflicts. Reconcile every source and verify that the JSON is usable by the
normal mapping consumer; do not equate title mappings with physical-resource
coverage. Execute this outcome within S26 without opening another ACTIVE
stage, acquiring ROM bodies/artwork merely for title matching, or starting their
3D integrations. Existing S26 acceptance and final-delivery requirements remain.

Owner catalogue-binding direction, 2026-10-24 (CI-01/META-03, S26): consume the
full H: filename/index audit in the real resource pipeline, rather than stopping
at match counts or repeating individual provider searches. Preserve explicit
JSON provider bindings and reviewed manual naming/edition resolutions where
supported by the available evidence. Bind decisions to the current source path,
canonical game/edition, actual provider platform/ID and index provenance; reject
stale or conflicting overrides. Keep title matching separate from ROM identity
and physical-printing acceptance. Reuse acquired resources, retain unresolved
entries in the full census, and carry the corrected bindings through normal
preparation, import, publication/recovery and native acceptance. This continues
sole ACTIVE S26 and its existing single final-release boundary.

Windows acquisition reconciliation (CI-01/META-03, S26): explicit prepared
imports may retain the actual completed provider response instead of spending a
second request on the same archive. Verify its captured request, exact raw hash
and size, current Drive artifact/version, canonical edition, provider/platform,
typed media and provenance. Keep the original retrieval time, exclude ratings,
and run classification, durable job commits, artwork binding and Drive publication
through the existing owned lane. Missing/changed prepared evidence pauses that
import without silently starting another crawl. Existing fresh-lookup imports
and saved jobs remain supported. This implements the already-authorized Windows
workflow; it does not weaken physical-edition or coverage acceptance.

Owner artwork-quality direction, 2026-10-23 (CI-01/META-03, S26): when artwork
faces need acquisition/replacement, request candidates from both LaunchBox and
ScreenScraper and choose the best compatible resource per role. Provider order
and image dimensions alone must not decide quality. Preserve NintAndBox carton
geometry/panels, edition constraints, source hashes, colour continuity and the
normal publication lane. Record candidate comparisons and selected/rejected
reasons. Standalone label textures and pictures of complete cartridges are
different roles. Measured nominations do not establish visual acceptance.

Owner coverage direction, 2026-10-23 (CI-01/META-03, S26): prioritize reaching
at least 80 percent usable resource coverage in each of the current G&W, NES and
GBA source ROM collections. Use the entire current source-archive census, retaining
revisions and modified releases in the denominator; keep derived patch builds
separate. This is a delivery milestone toward the existing full-collection scope,
not permission to omit the remaining archives, substitute artwork or weaken
identity/integrity/publication/recovery requirements. Count a source archive only
when its required physical-resource set is bound and published/recoverable through
the normal lane. Report acquisitions, references and native testing separately.
Prioritize collection-wide supported batches rather than an alphabetical 25-ROM
acquisition cap. Top 25 remains the native testing sample. Maintain the same sole
ACTIVE S26 and single final release boundary.

ScreenScraper label correction, 2026-10-23 (CI-01/META-03, S26): preserve
provider-returned support selectors including bracketed member numbers such as
`support-texture(eu)[1]`, their region and support-number cross-checks through
typed-reference persistence, acquisition, cache recovery and publication. A single
cartridge label numbered 1 belongs to that cartridge; multiple disc members remain
individually bound. Do not infer source absence from a parser omission or a probe
that changed the returned selector. Reconcile conflicting public-source evidence
and invalidate cached parsed outcomes affected by an acquisition fix before
counting coverage. This corrects the existing resource gate, not its scope.

Owner Windows crawling direction, 2026-10-23 (CI-01/META-03, S26): run
explicit acquisition on Windows against the existing H: ROM collection, without
requiring ROM residency or a running crawler in the APK. Reuse the actual provider
matching/response models and retain exact archive/member hash provenance, ambiguous
and modified-edition safeguards, resumable outcomes, protocol quotas and measured
progress. H: is the Google Drive virtual unit, subject to the same remote/network
constraints; its pathname does not establish offline residency. Keep active
crawler caches/checkpoints and intermediates on E:, durable project datasets and
decisions on D:, and only validated curated publication on H:. Retire temporary
generations when they no longer serve current work or recovery. Default to metadata-only crawling;
reserve explicit bounded archive reads for evidence gaps, not every remote ROM.
Keep credentials private and ROM sources read-only. Prepared results are
not published/recovered/native-accepted coverage until those existing gates pass.
Do not remove the app's existing optional collection controls as an incidental
change. This continues sole ACTIVE S26 and its single final release boundary.

Owner edition-review continuation, 2026-10-23 (CI-01/META-03, S26): continue
the retained uncovered cohort, checking newly exposed source aliases against
actual release/printing and modification evidence. Prefer the Windows/H: path
and existing byte evidence before an owned download; use scoped matching/review; do not add
remote-body fetching to a metadata read or restart the broad paused job. Preserve
uncertain classifications and original jobs, retain explicit source/reference
printing provenance, and publish only supported resources through the existing
Drive lane. Verify resolved versus remaining roles on the same exact cohort.
This continues sole ACTIVE S26 without opening a new console or final release.

Owner uncovered-cohort remediation, 2026-10-23 (CI-01, S26): select the next
25 uncovered source ROM archives in each of Game & Watch, NES and GBA using the
ranked-prefix/alphabetical-tail order, retaining exact edition identities and
the full-collection denominator. Where no uncovered physical-resource entries
remain, report zero rather than inventing a 25-item cohort. Trace missing roles
through matching evidence, source catalogues, acquisition, publication/recovery
and rendering. Identify and implement generic defects supported by that evidence,
then recheck the same cohort and record resolved versus remaining gaps. Preserve
ROMs, accepted identity/rating evidence, existing jobs and accounts. Missing
physical resources retain CI-01; do not weaken matching to fill counts. This is
within sole ACTIVE S26 and retains its single final-release boundary.

Owner Table Top optical-repair delivery, 2026-10-23 (CI-01/03, S26): inspect and
integrate the supplied four-model overlay for CJ-71, CM-72, SM-73 and PG-74.
Preserve exact existing ROM/visual-edition identities, shared physical-width
calibration, cartons and the separate Panorama/Wide Screen resources. Verify one
upright illuminated game image, a shaded untextured physical LCD beneath the roof,
and the converted native presentation. Retain source/derived hashes and credits.
The supplied reflection is a static proxy; three sibling cabinets have estimated
family geometry/lettering and two screens use rectified box illustrations. Preserve
those disclosed limits; do not claim live optics, factory CAD or emulated frames.
This resource repair remains within sole ACTIVE S26 and does not close its wider
full-collection, launch, patch-catalogue or final-release gates.

Owner Game & Watch scale/layout correction, 2026-10-23 (CI-02/03): correct
relative carton/hardware dimensions and the distribution of multi-edition pairs.
The Donkey Kong Jr. New Wide Screen carton must not dwarf its handheld; preserve
real or explicitly evidenced inferred dimensions in shared scale rather than
shrinking contents to a shallow carton axis. Verify all supplied hardware,
including CJ-71 Table Top, in the actual settled sequence; a capture before its
turn does not establish a missing model. Preserve exact source/edition bindings,
artwork, extraction clearance, organic inspection and the shallow rear-centre arc.

Owner floor-visibility correction, 2026-10-23 (CI-03, already authorized):
the installed shared floor is too faint and detached to read beneath the models.
Keep the single diffuse red ellipse and its zero-alpha edge, strengthen and spread
its illumination beneath the composition without changing physical model scale,
camera, controls or upper gallery. Verify actual native single/multi-model views;
widget presence alone does not establish visible floor acceptance.
Use the same model-stage predicate for the floor and background playback. During
a 3D model overview, retain the themed red background, retire the old background
video player and slideshow, and omit their playback control. Keep the existing
video/resource modes available outside that stage; do not change saved preferences.

Owner core-appearance addition, 2026-10-23 (already authorized, CORE-LOOK-01):
configure the installed RetroArch cores for the original systems' CRT or LCD
appearance, using available compatible presets and the owner's mGBA example
`lcd-grid-v2-gba-color-motionblur` as a reference. Inventory actual installed cores,
shader assets, renderer compatibility and existing effective overrides first.
Preserve unrelated input, saves, accounts, controls and video-driver settings.
Use per-core or content-directory binding where a core emulates different display
families; do not impose a GBA LCD treatment globally. Retain exact before/after
configuration and an applicable rollback, verify effective selection and actual
rendering with available owned content, and report any unverified core explicitly.
This is installed-core appearance configuration within the sole ACTIVE S26 stage,
not authorization to open more console/model integration stages. Coordinate device
writes with the current signed update and retain the original collector job.

Owner launch/patch extension, 2026-10-23 (already authorized): implement
PATCH-LAUNCH-01 and PATCH-CHAIN-01 in COLLECTION_PATCHES_SPECIFICATION.md within
the sole ACTIVE S26 stage. Before the ordinary launch animation, offer compatible
patches and verified builds for the exact selected original; original play remains
the default. Resolve declared prerequisite patches in order and validate each
intermediate input. Preserve originals, cancellation, exact modified-edition
save/rating identity and the normal launch pipeline. Keep observing original NES
metadata job 109; do not restart it or discard full NES/GBA coverage requirements.
The owner explicitly postpones a hack-specific 3D launch variation: record that
separate future design without implementing it or making it a current release gate.

Owner measured-progress correction, 2026-10-22: show determinate progress for
metadata and artwork jobs once their committed item snapshot exists. Derive the
total from every item outcome count and processed from total minus pending;
provider request count is not the denominator. Show processed/total, percentage
and remaining items, keeping metadata and artwork phases separate. Review,
unmatched and failed outcomes are processed, never accepted resource coverage.
Paused/quota/offline jobs retain their actual fraction; an empty selection must
not look like successful full coverage. Indeterminate activity is limited to
preparing an operation whose item snapshot is not yet available. Apply this to
the collector and provider summary, preserving the running original NES job,
its durable identity, provider, checkpoint and normal pause/resume behavior.
Verify focused lifecycle/widget cases and the signed native screen; no restart
or fabricated progress. This remains within the sole ACTIVE S26 stage.

Owner conversion-validation correction, 2026-10-22: verify text orientation in
the Python carton conversion pipeline. Judge the actual assembled panel with its
UV mapping, not material names or raw texture rotation alone: a rotated scan can
be compensated by its UVs, and a source material named front may be rear-facing.
Report upright, rotated and insufficient/ambiguous OCR evidence separately; do
not certify unreadable/stylized art from a loader flag or automatically rotate a
model from weak OCR. Correct genuine source/panel/conversion faults with geometry,
normals, pivots, hinge axes, translations, pose centres and animation verification
kept together. A gallery-only orientation transform does not fix the source or
establish unboxing acceptance. Preserve originals and bind review to exact hashes.
Exercise closed/open poses and retain OCR/pixel evidence for accepted imports.
Keep S26 the sole ACTIVE stage; badge integration, full NES/GBA coverage and the
single final release remain required.

Owner score-placement correction, 2026-10-22: carry the established GBA front-face
badge contract into the NES gallery. Scores belong at the carton's front upper
right and cloud/local availability at its front lower right; both travel with the
actual surface through selected yaw, idle pose and Reduced Motion. Remove the
NES card-space badge stack. Preserve source artwork/geometry, asynchronous score
updates, score-overlay preferences, exact edition ownership, and both browser
entry points. Record the same rule in the reusable console integration skill.
Verify actual supplied/reconstructed NES cartons on the signed native candidate;
widget layout alone does not establish attachment to the rendered face. Keep
S26 as the sole ACTIVE stage and retain the full NES/GBA collection coverage gate.

Owner resume and coverage correction, 2026-10-22: resume S26 and complete resource
coverage for every ROM in each integrated console's collection before moving on.
This explicitly includes GBA backfill as well as NES. The eligible Top 25 is the
native testing sample, not the acquisition, reconstruction, binding, publication
or recovery limit. Inventory every archive and its actual game/edition identity;
reuse compatible resources across proven variants without counting editions as
distinct games. Record all required roles as available, absent, invalid, uncertain,
evidently inapplicable or specifically owner-accepted limitations. Do not silently
drop unranked releases, hacks, translations, unlicensed games or aftermarkets;
their own resources/bindings may differ and cannot be replaced by a base game's
artwork without authorization. Exhaust the approved source/fallback chain for
actionable gaps. Small provider/import batches are transport limits, not scope
limits. Verify full coverage and integrity through the production resource lane;
test actual Top 25 workflows plus relevant edge cases. Update source and installed
integration skill to enforce this distinction and the stop-before-next-console
gate. Keep S26 as the sole ACTIVE stage. The floor review remains with the next
cohesive implementation; no separate floor-only installation is required.

Owner pause, 2026-10-22: pause execution for today. Review the diffuse floor with
the next implementation rather than performing its native acceptance now. Keep
the committed change and existing signed CI run; do not install or start another
implementation while paused. This changes review timing, not the unverified
appearance into an acceptance pass. Preserve all remaining NES/S26 requirements.

Owner floor treatment, 2026-10-22: default all consoles' lower 3D collector and
game presentations to a slightly brighter red pool beneath their models. Use a
perspective ellipse whose edges dissolve fully into the existing red background,
without a visible disc, rim or platform. Multi-model arrangements share one pool.
Preserve model scale, framing, controls, hit testing and Reduced Motion. Keep
upper gallery cards and non-3D/resource screens unchanged. Apply this through
shared presentation paths rather than a console allowlist; include the NES launch
scene's background. Verify single and multi-model views on Thor and ordinary
compact/portrait layouts. This remains within the sole ACTIVE S26.

Owner foam correction, 2026-10-22: packing foam belongs inside the NES carton
after removing the cartridge. Keep it seated in the box throughout extraction,
without a separate display position or additional animation phase. Preserve its
actual geometry and the cartridge/sleeve clearance above it. Settle the extracted
cartridge and sleeve on the same support plane as the carton. Verify the actual
native transition and settled composition within the sole ACTIVE S26.

Owner supplied-model continuation, 2026-10-22: use the reviewed `nes-box.glb`
construction for compatible missing NES cartons, retaining matched game-specific
artwork and complete source-specific cartons. Preserve the nested opening/closing
hinges, separate foam, real-scale calibration and estimated-dimension disclosures;
verify contents seating, extraction, artwork and actual native presentation.
Inspect and add the supplied yellow multicart beside the Dendy-compatible clone
in the collector composition when compatible. Keep it a display prop with its
own original artwork and attribution, not a binding for unrelated owned games.
Retain the existing scene props, comparative scale and camera-framing contract.
These additions remain within the sole ACTIVE S26 and its final delivery gate.

Owner gallery continuation, 2026-10-22: fix the NES gallery rendering together
with its applicable acquisition/composition, model binding, metadata publication,
recovery and native-view prerequisites. Preserve the existing ranked cohort and
authentic labels. Register The Cover Project as another potential artwork
fallback, using https://thecoverproject.net/view.php?cover_id=28510 as the checked
example; it is a custom US/NTSC Universal Game Case cover for Super C by
Thorr_Warrior, not an original NintAndBox-style carton reconstruction. Preserve
that distinction and actual source identity; registration alone does not add a
provider implementation or replace current suitable sources. The sole ACTIVE
stage remains S26, with its existing single final release boundary.

Owner donor-composition correction, 2026-10-22: the existing cross-collector GBA
policy already permits regional/non-English NintAndBox donors with matched
English LaunchBox front/back substitutions and the Sapphire global colour-cast
correction. Apply it before generic flat-art reconstruction or declaring a
resource gap; inspect the original archive/retained catalogue rather than
inferring absence from partial extraction or a USA-ROM binding. Preserve donor
geometry, sides/flaps, animation and source edition, plus per-face provenance;
the derivative remains a composite rather than an asserted original USA SKU.
Use the same derived front for preparation and the carton. Update source and
installed integration skill and perform the owner's requested bounded independent
consistency review. This clarifies existing authorization within the sole ACTIVE
S26; it does not start a later stage or waive remaining native acceptance.

Owner pipeline correction, 2026-10-22: audit and carry forward the full existing
GBA pipeline, including missing-box reconstruction from LaunchBox with
ScreenScraper fallback after the applicable NintAndBox sources. Recover and apply
the already-approved best-effort flat-art/neutral-face reconstruction rather than
classifying a missing dump binding as an external resource gap. Wire the resulting
edition-owned packaging through publication/recovery into both NES gallery and
game scene; preserve authentic labels, ordering and supplied complete models.
Update the integration skill with the full source-to-native checklist so the
owner supplies genuinely missing resources rather than repeating implementation
steps for each console. This expands the current NES correction to its omitted
box pipeline; GBA/G&W launch adaptations and Socket review remain held. Existing
single-stage and single final release requirements remain unchanged.

Owner focus correction, 2026-10-22: work only on the NES ranked-order,
score-badge and authentic cartridge-label failures until this bounded outcome
is verified. Reproduce against the installed candidate, trace any remaining
defect and verify both browsing entry points with the actual ranked cohort.
Missing cartons do not excuse these failures. Hold GBA/Game & Watch launch
adaptation and the later Socket review; their requirements remain recorded,
not waived. Keep the existing single ACTIVE S26 and single final release boundary.

Owner NES/GBA sorting and score parity, 2026-10-22: apply the established
default Top 100 canonical ranked prefix followed by the alphabetical tail to
the ordinary console browser as well as the main Library. Preserve explicit
Top/rating filters, release preferences, exact bindings and the full unrated
tail. NES and GBA use the same accepted score policy and source-labelled badges;
missing NES rating inputs must be resolved through the upstream workflow,
not invented labels or browse-triggered scraping. Verify both console scopes,
publication refresh and actual native order/badges within the existing S26.
Register these acceptance rules in CI-02 and the installed integration skill.
Choose initial focus/secondary preview from the finished ranked view, not loading
groups. Apply default ordering even before an installation index is available;
retain actual selected identity across later publications.

Owner library-loading regression, 2026-10-22: resolve the recurring long native
library entry before starting NES resource collection. Current evidence shows
33 seconds in discovery after metadata readiness. Preserve canonical ranking,
scope/filter intersections, edition/release preferences, exact file binding,
cancellation and complete result membership. Remove the proven repeated work at
its source; no timeout, delayed reveal, retry or incomplete first result may stand
in for a fix. Verify the real NES entry on Thor with app-monotonic phase timings,
alongside focused correctness/resource regressions. This remains an advancement
blocker within the sole ACTIVE S26, not a new implementation stage.

Owner upstream-resource clarification, 2026-10-22: verify the authorized console's
actual eligible distinct Top 25 metadata/artwork in the configured Google Drive
root before accepting scene resource coverage. Distinguish ranked members from
installed animation fixtures and upstream absence from recovery/binding/rendering
defects. A completed job selecting zero eligible games in a non-empty collection
does not verify a populated Top 25; establish accepted ranking inputs and actual
coverage, without invented ranks or silent empty-cohort acceptance. Trace required
edition-bound resources through Drive, shared cache, app
projection and the native scene; a fallback sticker or label-ready diagnostic is
not verified authentic artwork. Record this in CI-01 and the integration skill.
Resolve actionable pipeline defects before dependent acceptance; retain the
existing resource gate for genuine missing assets. No additional stage or partial
release is authorized.
Resolve exact duplicate media references as one resource while preserving genuine
same-region ambiguity, disc-member bindings and original provider evidence.

Owner information-panel refinement, 2026-10-22: slightly blur the scene beneath
the translucent game-information and hardware-history panels. Clip the backdrop
effect to each rounded panel; keep its text/buttons sharp and the surrounding
scene clear. Preserve slow rotation, Reduced Motion and existing Info/Back
behavior. Record in CI-04 and the integration skill; verify the rendered panel
on the signed native candidate within the same ACTIVE S26 stage.

Owner arc/interaction correction, 2026-10-21: the shallow multi-edition arc opens
toward the viewer, with the central edition slightly behind the outer editions.
Do not bow the center toward the viewer or enlarge that model to imply priority.
Remove floating magnifier buttons from the overview; tapping a model itself
enters inspection. Retain edition identity, sequential unboxing, separate gestures,
reserved edge areas and the existing inspection/history controls. Register this
in CI-03/04 and the integration skill, then verify actual native appearance.

Owner idle tutorial/trivia request, 2026-10-21: after 20–30 seconds without human
input, show a subtle bottom-margin “Did you know?” message. Use 25 seconds and
rotate contextual control hints and established hardware/game trivia while idle.
Touch, held gestures, controller input on either display and selection changes
hide it and restart the idle period. Suppress it during information, resources,
launch and backgrounding. Keep the full model viewport and controls clear; no
new buttons, unsolicited overlays, network fetches or effect on launch ownership.
The explicit presentation timer is not synchronization/completion control.

Owner lower-scene framing clarification, 2026-10-21: reserve approximately
10–15% at each edge for text and buttons. Fit the complete default composition
to the central 70–80% rectangle, targeting 12.5% margins. Preserve aspect ratios
and shared physical scale; an aspect-mismatched composition may leave more space
on its non-limiting axis. This supersedes the earlier 80%-minimum suggestion.
Apply to lower collector and browsing/unboxing scenes, including multiple editions,
without changing upper gallery cards. User inspection zoom and the deliberate
final launch zoom into the screen remain separate interactions. Register in
CI-03/08 and the installed integration skill; verify animated poses, controls and
representative viewports before accepting the current S26 workflow.
Measure against the full lower safe viewport once: titles, captions and corner
controls overlay the reserved edge areas instead of subtracting a second header/
footer from an already padded model canvas. Keep ordinary resource layouts intact.

Owner TV-placement correction, 2026-10-21: place the external television beside
the console when they share a support level, as in the supplied TV/NES composition.
Do not put the console directly in front of the same-level screen. Keep real
relative scale, common grounding, the controller centered in front of its console
and its cable at the right. Fit the camera to the complete composition and zoom
to the actual repositioned screen. CI-03 and the installed skill register this
rule; verify both screen visibility and insertion access from the launch camera.

Owner external-display resolution, 2026-10-21: two downloaded TV models are
provided for independent review/selection. Use the supplied Sony KV-1300E model
for the NES launch derivative after validation; preserve both original files,
source attribution and original collection scenes. Calibrate uniform shared scale
against the Sony service manual's 474 mm cabinet width; record the supplied
model's other dimensional differences rather than distorting it or claiming
factory accuracy. Its actual curved screen supplies power/zoom anchors. The TV
resource absence is resolved; S26 resumes as the sole ACTIVE stage. All remaining
integration/native acceptance and the final single-release gate still apply.

Owner gallery correction, 2026-10-21: G&W carton cards must use the same GBA
resting orientation as well as its selected sweep/glow. Remove the flatter
per-console idle angle; verify visible side depth for unselected, selected and
Reduced Motion states in the actual gallery. CI-02 and the integration skill
record this rule. This is authorized within the current integration work, not
permission for a separate partial release.

Owner reusable console-integration instruction, 2026-10-21: the included
[CONSOLE_INTEGRATION_CONTRACT.md](CONSOLE_INTEGRATION_CONTRACT.md), CI-01..08,
registers the shared box-gallery, lower-composition, per-game animation, physical
scale/cable, launch and validation requirements for each authorized console.
The reusable skill describes how to execute/review this contract; it does not
supersede the specification or activate broader console work. Existing S26
SCENE-01..05 and SOCKET-01 remain in their authorized order.

Owner missing-resource gate, 2026-10-21: if any required model, custom cartridge,
artwork or other integration resource is absent/invalid or cannot be bound
faithfully, pause that affected integration. Resume dependent implementation only
when the owner provides the resource, explicitly approves a concrete workaround
or acknowledges the specific limitation. Record the gap and decision against the
blocked acceptance criterion. No generic substitute, silent omission, partial
acceptance or release. Runtime missing-file/direct-launch handling does not waive
this implementation gate. Internally resolvable validation/binding work remains
actionable diagnosis, rather than an invented external impediment.

Owner shared-scale clarification, 2026-10-21: models sitting alongside one another
must use real physical dimensions where obtainable, in one common scene scale.
Apply this to consoles, handhelds, boxes, cartridges, controllers and other props;
move/fit the camera around the composition rather than independently enlarging
each object to an equal display size. Record dimension sources and uncertainty.
Individual gallery cards may retain independent framing, because they do not
assert a shared physical arrangement. CI-05 defines the corresponding review.

Owner S26 closure instruction, 2026-10-21: register the authorized three-system
3D interaction and the Socket dependency/attribution evaluation as the remaining
S26 extension, after the current ICON/NES delivery. The previously delivered
Drive-only/rebranding scope remains historically verified in v1.10.0; the new
S26 extension is NOT STARTED while S25's current batch is ACTIVE. After that batch
passes, park wider S25 under this owner-directed sequencing hold and activate S26.

- SOCKET-01: as S26's last implementation/reconciliation step, inventory the
  actual remaining Socket dependencies and provenance of geometry, textures,
  animations, shaders/code and other imported resources. Evaluate whether the
  importer is still required after G&W/NES/GBA redesign. Remove or narrow it only
  where complete replacements make that correct without breaking supported media
  formats or existing imports. Retain required source/derivative attributions and
  licenses; expansion or redesign alone does not establish independent provenance.
  Record the evidence, retained/removed dependencies and justified credit wording
  in the existing resource report, verify the resulting setup/runtime/package,
  then perform S26's final signed release and independent delivery verification.

Owner unified 3D interaction authorization, 2026-10-21: finish the current
ICON/NES-01..06 task and its verified delivery first, then implement the approved
3D game-view interaction for Game & Watch, NES and GBA. This is ordered work,
not permission to interrupt unfinished current acceptance or release partial work.

- SCENE-01: the existing 3D scene becomes the game view in both ordinary and
  secondary-screen presentation. A launches an installed supported game directly
  from that view; cloud-only games retain their download/install action. Preserve
  selected ROM/revision, variant, installation ownership and existing launch owner.
- SCENE-02: Info while inspecting the cartridge opens game metadata in a partially
  translucent overlay; console inspection opens hardware history where available.
  Keep the inspected model visible in slow rotation, B closes information/zoom,
  and retain useful emulator, save, variant and resource-management actions in
  contextual actions/settings. Remove the separate game-detail Resources and
  trailers/images tabs from the normal flow without deleting imported resources.
- SCENE-03: on launch, continue the existing unboxing into compatible cartridge
  insertion, appropriate power-on/startup and zoom toward the console display,
  followed by the real emulator handoff. During the running launch animation,
  two A presses bypass the remaining animation and continue the same launch;
  B/Back interrupts it and cancels the pending handoff, restoring the scene.
  Skipping never bypasses ROM/save validation or creates another launch owner.
  Use each generation's documented startup,
  avoid duplicate simulated/emulator boot sequences, support skip and Reduced
  Motion, and preserve cancellation, selection/lifecycle ownership and offline play.
- Owner refinement, 2026-10-21: when an NES body participates in the boot
  sequence, include its matching wired controller with the plug seated in player
  port 1, the controller flat on the shared ground centered directly in front of
  the console, and only the cable routed in a tidy loop at the right; retain the
  source collector. This includes the owner's placement clarification.
- Owner cable refinement, 2026-10-21: use realistic controller cable lengths,
  measured along the curved centerline at the hardware's physical model scale.
  Keep the controller centered in front and coil the slack on the right. The
  front-loader uses a nominal 230 cm exposed cable, based on a reported original
  controller measurement of about 227 cm; this is a modeling reference rather
  than a factory tolerance claim. Retain the target, measured length, scale basis
  and reference in the private authoring receipt. Other wired bodies need their
  own applicable hardware reference rather than inheriting a miniature lead.
- SCENE-04: choose randomly among available validated compatible console models
  for that launch. Hold the chosen model/slot/pose stable throughout the attempt;
  exclude incompatible cartridges, decorative collector scenes and unavailable
  resources. Game & Watch uses the selected game's valid handheld exterior and
  appropriate LCD activation, with no invented cartridge or unrelated firmware.
- SCENE-05: validate all three complete native workflows, compatible model choice,
  translucent game/hardware information, controller/touch navigation, interruption,
  Reduced Motion, real emulator integration and resource-incomplete direct-launch
  behavior. Reconcile the integrated result and deliver one subsequent normal
  signed release with independent download/package/installed verification.

SCENE visual/integration contract (implementation detail, 2026-10-21): preserve
G-Shop's existing background, typography and controller conventions. At Thor's
1920x1080 primary and 1240x1080 secondary displays, the scene fills the available
canvas; keep persistent chrome to a compact title and corner information/actions.
Use at least 44 logical-pixel touch targets. Information follows the existing
Game & Watch panel (16-pixel inset/radius, partially translucent dark material,
scrollable within the safe viewport); the selected inspected model stays visible
and uses the existing slow information rotation, disabled by Reduced Motion.
Move edition/reference choices into contextual actions while preserving visible
physical-reference uncertainty in information/selection, not guessed SKU claims.
Check smaller single-display layouts as well as the actual dual-screen view.

Use the existing owned-ROM/save/companion launcher as the sole handoff owner.
The main engine owns selection and attempt state; a secondary renderer receives
only local rendering facts and returns generation-bound readiness/final-frame
signals. Never use a watchdog or estimated animation time to authorize handoff.
The two additional A presses use Flutter's double-tap gesture window; B/Back,
selection change, route loss or backgrounding cancels an uncommitted attempt.
A committed Android handoff is a separate boundary and cannot be retroactively
cancelled. Keep the chosen compatible console stable until completion/cancellation.

NES needs an external display in the launch composition, rather than inventing a
built-in screen. Retain the original supplied hardware and collection scenes;
prepare bounded, attributed launch variants/slot and screen anchors where needed.
GBA's available AGB/SP bodies may be extracted from its existing private scene,
with source credits retained. Original G&W games activate their LCD/selected game,
without an invented cartridge or universal Nintendo boot logo. Startup ownership
must respect the actual emulator/BIOS behavior so branding is not played twice.

Owner supplied-model continuation, 2026-10-21: review the three nes-models ZIPs,
preserve their credits/limitations and use their prepared console and cartridge
meshes in this same ACTIVE S25 batch. Expand the collector scene with the other
console bodies in a shallow arc, preserving its original cartridge/box props
unless a concrete visual improvement justifies a replacement. Keep distinct
Nintendo Famicom and Dendy-compatible clone identities. Preserve the original
GLBs and inspection animations; do not infer exact production PCBs, retail clear
editions, or manufacturing variants from the supplied reference models alone.
After this foundation is integrated and validated, wire and validate per-game
unboxing: the matched animated carton, dust protector when appropriate, and the
selected physical cartridge shell/finish with its separate personalized label.
Keep this required continuation in the same delivery scope; no partial release.

Owner NES continuation, 2026-10-21: integrate the approved ImageGen G icon into
app resources, launcher/splash, README and normal APK delivery, then move to NES.
Resume S25 as the sole ACTIVE stage for this bounded icon/NES batch. S26 remains
COMPLETE. Existing wider gallery requirements remain separate; this batch cannot
claim acceptance for uninspected consoles. No intermediate public release.

- ICON-01: use assets/branding/gshop-icon-imagegen.png as the approved source;
  update all current icon consumers and reproduction tooling, retaining original
  generation provenance and upstream credit. Verify the actual final APK/resources.
- NES-01: inspect and privately import the supplied NES-ad1ba0a5.glb as the NES
  console-section secondary preview. Preserve authored objects/materials and
  attribution, record any necessary bounded display conversion, and verify real
  rotation, gestures, Reduced Motion and route/lifecycle ownership on Thor.
- NES-02: deploy the prepared 623 NES/Famicom carton editions as reusable private
  resources, including real Open/Close clips. Integrate boxes with exact known
  collection editions through the existing media lane; preserve regional/printing
  distinctions and honestly report unbound or missing artwork. Do not replace
  uncertainty with a guessed title-only physical edition or duplicate ROM data.
- NES-03: cover original front loader and NES-101/top-loader bodies, standard
  three/five-screw cartridge revisions and grey/gold materials. Reuse physical
  geometry where correct; preserve edition-specific labels and explicit ambiguity.
- NES-04: census actual owned NES releases and add reusable Tengen, Camerica,
  Color Dreams/Bunch/Wisdom Tree, AVE, Active Enterprises and Aladdin shell
  families where represented. Preserve PCB visibility for transparent shells and
  distinguish licensed/unlicensed releases. Regional console markings, Sharp TV,
  service/FamicomBox/competition cartridges follow retail requirements; optional
  showcase assets are not prerequisites or invented missing collection meshes.
- NES-05: verify the integrated real selector, carton/cartridge selection and
  affected offline/metadata/controller/dual-screen behavior, produce a physical
  family and edition-binding coverage report, reconcile focused host/native
  checks, commit and publish one normal final signed release with independent
  public source/version/signature/hash and installed-package verification.
- NES-06: after validating the supplied-model foundation, integrate per-game
  unboxing using the selected matched carton's real opening articulation, a
  removable dust sleeve where applicable, and the selected cartridge shell,
  finish and separate game label. Preserve explicit physical-edition uncertainty,
  Reduced Motion, selection/lifecycle cancellation and the existing launch owner.
  Validate the complete sequence on Thor before the same final release.

Reference evidence: the owner's linked Legend of NES hardware/cartridge/Tengen
photographs and catalogue, checked 2026-10-21, guide physical classification;
ROM names alone cannot prove screw revision, shell colour or regional printing.

Owner source decision, 2026-10-21: Google Drive only. GSHOP-02 now explicitly
removes RomM, SMB, FTP, Web and standalone local-library setup/discovery as active
collection modes. Preserve downloads, offline play, saves, imported resources and
all retained integrations. Existing legacy configuration/provenance stays readable
for migration/recovery, without executable legacy network adapters or setup routes.
Drive mapping/destination configuration remains available. This resolves the prior
external scope blocker; S26 resumes as the sole ACTIVE stage. Complete all S26
criteria and deliver one normal verified release; no additional approval gate.

S26 implementation contract, 2026-10-21 (already authorized): the G&W gate
is delivered in normal v1.9.24. S26 is the next authorized implementation stage;
its current execution status is in the GitHub issues. Remaining S25 criteria
are parked only under the owner's sequencing instruction and must resume afterward.

- GSHOP-01: rebrand the maintained product, Dart package, application symbols,
  user-visible localized strings, notifications, current documentation and fork
  repository to G-Shop. Retain upstream attribution, license text and historical
  evidence; do not rewrite facts or remove credit. Keep the existing design and
  controller/two-screen behavior. Replace the R monogram with an authored G mark.
- GSHOP-02: Google Drive is the only active collection source. Remove RomM,
  SMB, FTP, Web and standalone local-library setup/discovery, including their
  executable adapters and pairing/discovery paths. Preserve legacy config decoding
  and provenance for recovery, without reactivating removed integrations. Keep
  downloads, offline play, owned file recovery, saves, metadata, companions,
  imported models and patches. No S23 acquisition implementation is opened.
- GSHOP-03: preserve the production application ID, signer, UID, secure-storage
  namespace, database names/schema contents, configured paths, exact source/game
  identities, persisted protocol/ownership markers and scheduled Android service
  component identity. These identifiers form the installed update/data boundary,
  not current product branding. Native manifest/JNI package ABI remains compatible.
  Rename internal Dart symbols/package and paired live channel names together;
  update secondary/background Dart entrypoint package URIs. Never recreate the
  user's library, revoke access, rename cloud folders or move/delete user files
  merely to change the product name. New metadata roots may use G-Shop Metadata;
  existing R-Shop Metadata roots must still validate without mutation.
- GSHOP-04: preserve existing encrypted migration/rollback format and its legacy
  import recognition, configuration round trips, OAuth Android package+certificate
  registration, cloud ownership checks and update/install continuity. Document
  intentional legacy wire/path exceptions rather than silently breaking them.
- GSHOP-05: verify complete affected host workflows plus actual signed in-place
  Thor update, retained settings/data/imports and Drive-backed cached browsing;
  inspect G-Shop branding, lower-screen rendering and required live integration.
  Publish one normal final release after all S26 acceptance passes, using the
  existing signing/release channel and renamed repository, then independently
  retrieve/version/signature/hash/source verify it against the installed package.
  No partial rebrand release. The source boundary is now resolved by the owner.

Owner selector clarification, 2026-10-20: the Game & Watch selection must show
the supplied multi-console collection as a large rotating 3D scene on the
secondary display. Hide only its separate Display_board mesh; retain all 63
console placements, including tabletop controls. This is distinct from library
cards and per-game edition previews. Prepare a bounded overview import from the
verified collection, preserving originals and recording any overview reduction;
reuse the existing console turntable, gestures, reduced-motion and route/lifecycle
ownership. Verify actual lower-screen rendering and rotation on Thor. Missing
selector integration is an advancement blocker within the same ACTIVE S25 batch.

Owner Helmet correction, 2026-10-20: CN-17 denotes the bug-fixed MCU/program
revision of Helmet model CN-07; that alone does not establish a distinct exterior.
Reuse the supplied Helmet exterior for both exact ROM sets, preserving filename,
CRC, selected ROM-set identity and selection/lifecycle ownership separately from
the shared physical model. Do not duplicate the same exterior in the lower view
or require a fabricated second mesh. Reuse the available reconstructed Helmet
family carton as shared packaging presentation, explicitly recording that a
distinct CN-17-specific carton has not been established. The eight supplied
cartons did not contain Helmet; its scan reconstruction remains separate evidence.
Report ROM-revision bindings, available physical designs and packaging coverage
as separate measures. This supersedes prior CN-17 missing-exterior/box assertions
and the test expectations derived from them; it does not weaken exact ROM identity.

Owner autonomous continuation, 2026-10-20: after the current Game & Watch
integration is verified and delivered, proceed with S26 without waiting for the
owner to return or requesting another implementation approval. S26 is now an
implementation instruction, extending the earlier evaluation objective: remove
the original R-Shop integration and rebrand the repository/internal references
to G-Shop, retaining the Drive-backed library and our on-device functionality.
Establish its migration/update/OAuth/configuration acceptance from the existing
S26 scope and preserve user data, signing and working integrations. Keep one
ACTIVE stage, reconcile retained S25 work at the actual transition, and do not
claim wider model/cinematic acceptance merely because the G&W batch closes.
The full reusable carton catalogue remains required; no representative-only
stopping boundary or new owner approval is introduced.

Owner full carton catalogue correction, 2026-10-20: prepare every box edition
in the NintAndBox 2026-03 archive, not merely regional representatives. The
purpose is a reusable private 3D box library from which app integration can
select editions later. The verified census has 2,527 genuine edition folders
across eight platforms, including 85 Game & Watch and 2,442 other editions;
the earlier 2,528 snapshot included a metadata directory. Verify and reconcile
the actual inputs rather than treating a snapshot as a completion target.
Resume the same explicitly requested agent for bounded repetitive asset work,
with editable packed Blender sources, self-contained GLBs, opening/closing
animations, exact scan provenance and per-edition conversion/verification status.
Reuse exact prior conversions where supported, without duplicating or modifying
main-owned runtime work. Representatives do not satisfy full-catalogue coverage.
Record genuine unsupported source conditions per edition and resolve what the
available scans permit; do not silently stop after examples or claim gaps as
converted. Main retains requirements, integration, acceptance and final delivery.
This remains within sole ACTIVE S25; broad app integration is not authorized by
preparing assets for later selection.

Owner hardware refinement delivery, 2026-10-20: review and integrate the supplied
63 handheld variants, eight retained cartons and opening Diskun protective case,
including BF-107 and the refined handhelds, preserving exact hardware identity,
source animation semantics and the Crystal aperture correction where applicable.
Validate local delivered bytes against the per-file ledger before importing;
the earlier (2).zip was an old 39-GLB copy. The now-supplied six models ZIPs,
three editable ZIPs, four selector ZIPs and docs ZIP are the replacement input.
Treat packaged scripts/documents as source material for inspection, not authority
to execute them. Verify standalone models and joined collection scene separately,
then update the real collection/model/box census and final native evidence.
Include the completed integrated batch in the existing one normal verified
1.9.24 release, without publishing intermediate work.


Owner other-generation carton preparation, 2026-10-20 (explicit agent request):
prepare animated 3D boxes covering every console generation supported by the
NintAndBox 2026-03 archive. One same-model Low-effort agent may perform bounded
asset preparation and verification, using separate task-owned output; main keeps
specification, architecture, integration, reconciliation and final delivery.
Inventory actual archive platforms and packaging families, prepare usable editable
Blender/self-contained GLB carton models with Open/Close animation and exact scan
provenance, and report representative versus per-game conversion counts honestly.
Do not claim one example converts a whole platform library. Reuse validated GBA
work where appropriate; main retains Game & Watch ownership. Required local asset
deliverables include catalogue, reconstruction source, closed/open visual and hinge
verification and source limitations. This adds asset preparation inside sole
ACTIVE S25; it does not authorize unrelated runtime changes or intermediate releases.

Owner Crystal Screen and carton reconstruction, 2026-10-20 (explicit extension):
use installed Blender to diagnose and correct the improperly rendered Climber
and Balloon Fight Crystal Screen windows. Compare source meshes/materials,
conversion and actual native rendering; do not dismiss the visible defect as
intended or fabricate gameplay. Reconstruct as many exact-edition missing boxes
as the existing NintAndBox Game And Watch scans support, retaining originals,
scan provenance, reviewed panel orientation and honest inferred dimensions/folds.
Validate the eight owner-supplied boxes as well. Integrate usable exact boxes
privately into the sequential lower-preview pipeline and shallow semicircle.
With broad collection coverage, show one exact primary closed box per library
card using the established GBA presentation; retain an honest handheld fallback
where an exact box is absent. Do not change ROM identity or borrow another
hardware edition's packaging. Report each conversion/integration status, source
limitations and remaining collection/model/box counts. Acceptance includes
Blender inspection/render evidence, face/UV/flap and real-import checks, complete
host integration and signed native Crystal windows, representative reconstructed
cartons, multi-edition unboxing, library/inspector and Reduced Motion/lifecycle.
Deliver this with the existing batch in one normal verified 1.9.24 release;
S25 remains sole ACTIVE and no intermediate release is authorized.

Owner sequential G&W unboxing, 2026-10-20 (explicit scope extension): use
available exact-edition imported boxes and handhelds in the lower preview. For
each associated edition, play its supplied box opening, extract the closed
handheld through the opening, then unfold the handheld where supported and settle
it resting in front of its box. Run one edition at a time in primary/catalogue
order, then retain the shallow semicircle of box/console pairs. An edition with
no supplied box stays honestly unboxed and may unfold using its own clip; never
borrow another edition's box or fabricate packaging. This explicitly resumes the
G&W cinematic path previously outside the bounded expansion. Keep exact primary
library/Resources views and ROM identities unchanged. Reuse source geometry,
textures and hinges, with depth-correct box/handheld composition and uniform fit;
these are presentation fits, not claimed measured physical dimensions. Start only
after all displayed GPU frames are ready; selection changes invalidate the old
sequence. Reduced Motion settles directly; lifecycle pauses/resumes the same
sequence. Inspecting during playback settles it before entering the existing
inspector; information rotation affects the selected handheld only. Preserve
independent manual poses/folding, source panel and controller return behavior.
Acceptance: real eight imported pairs, deterministic multi-edition sequencing,
missing-box behavior, collision/viewport checks along extraction and settled
poses, readiness/lifecycle/selection/Reduced Motion, existing GBA workflow, then
fresh signed Thor box motion and combined UI evidence. Include the whole batch in
the one final normal 1.9.24 delivery; S25 remains the only ACTIVE stage.

Owner model inspection refinement, 2026-10-20 (explicit scope change): remove
per-model white edition captions from the lower overview. Arrange multiple
models on a shallow projected semicircle: the primary toward the front/centre,
outer editions farther back and angled inward. Preserve exact primary metadata,
independent model poses and selectable hit targets; all models fit the canvas. Keep the game heading
and one primary model per library card/Resources. Tapping a model or its enlarge
control opens that exact hardware edition in an enlarged inspector; show its
edition name there. A corner info button opens a partially translucent frame with
the model visible underneath, presenting short factual reference information and
an attributed, explicit NintendoGameAndWatch.com source link for that exact
hardware edition. Use the site's matching series/model pages, not the Wide Screen
page for every edition. Never borrow facts for an absent/modern reference entry
or use site metadata to change ROM identity. Keep metadata factual and compact;
no copied articles, photographs, embedded scripts or invented missing details.
The model enters slow full rotation (one turn per 120 seconds) only while the
information panel is open, respecting Reduced Motion and app lifecycle. Closing
it restores normal inspection behavior and the prior pose. Enlarging/closing a
model preserves independent model poses and the overview selection. A new game
selection clears the inspector and panel. Touch and the existing controller Game
actions menu must reach model selection, information and return to overview;
Back closes information before inspection, without launching/downloading a ROM.
Design contract: on Thor's 1240x1080 lower display (369 dpi, 537.67 logical width),
clean one/two/three-model overview, at least 44 logical point controls, bounded
scrollable translucent information within the model canvas, readable headings and
no clipped controls at normal or 1.3 text scale. Verify real primary/visual-edition
identity, overlay/motion/lifecycle/selection contracts on host, then the served
signed Thor workflow and images/video before the one final normal 1.9.24 release.
This explicitly replaces earlier visible overview-caption acceptance; prior
asset geometry/texture/hinge evidence remains applicable to unchanged imports.
S25 remains sole ACTIVE, with no extra box/unboxing stage or approval checkpoint.

Owner conditional category correction, 2026-10-20 (already authorized): within
this same S25 batch, show Commercial/Hacks only when represented in the selected
console's complete collection classifications, and Patches only for a configured
console with a published cached patch index or saved build/recipe. Never infer
availability from the currently filtered, searched, installed or favorite result.
Use the same visible categories for touch, controller cycling and selected index;
reset an unavailable selected category when switching consoles or refreshing data.
No console blacklist or speculative patch tab. Verify absent tabs for a normal
Game & Watch collection, present categories/indexed patches where available,
search/filter stability, console changes and controller dispatch on host and Thor
before the single normal 1.9.24 release. No new stage or wider scope is introduced.
The real library card must receive the existing saved Reduced Motion preference;
repair the missing argument found by this screen regression and verify that
selected model motion stops without changing model identity or the saved setting.

Owner G&W coverage expansion, 2026-10-20 (already authorized continuation):
review `gamewatch-coverage-expansion.zip`, preserve its source/credits, import all
32 supplied handhelds privately and wire exact owned release aliases plus explicit
visual-edition groups. Keep S25 the sole ACTIVE stage and prior imports/boxes,
ROMs, launch bindings and app data unchanged. Use pinned MAME definitions and
actual archive CRCs for identity: Judge green/purple revisions stay distinct;
CN-07 Helmet must not be substituted for the unsupplied CN-17 revision. Shared
Balloon Fight/Climber program dumps cannot identify their physical housing: use
the MAME Crystal parent as an explicit primary display choice for the unqualified
owned label, expose available same-game alternatives with labels, and retain the
ambiguous hardware evidence in the private census. Do not claim those CRCs prove
one unique housing. Combined Mickey Mouse/Circus uses its explicit MAME parent,
with the reskin alongside. Preserve the earlier SMB primary choice. Report both
revision-aware ROM-entry coverage and unsupplied physical codes separately.
The later sequential-unboxing amendment above adds the explicitly requested box scope. Preserve source optical intent without fabricating gameplay; the later Crystal
Screen defect amendment above requires diagnosis and correction of its windows. Validate
all supplied conversions/textures/provenance, five source-evaluated hood hinges,
actual native affected model families and three-model labelled lower previews,
exact primary single library/Resources, selection and Reduced Motion/lifecycle
contracts. Finish one normal signed 1.9.24 release with independent public source,
version/signature/payload and installed Thor identity checks. Catalogue extension
must remain data-driven for visual-only editions. Missing unsupplied hardware is
reported honestly, not fabricated; wider S25 completion remains separate.

Owner G&W hardware-variant display, 2026-10-20 (already authorized and clarified):
the main library grid keeps one exact-ROM handheld per card. Only the bottom
game preview shows available hardware editions of that same game side by side,
including New Wide/Crystal SMB, original/2021 Zelda, and Wide/Table Top DK Jr.
Keep the exact-ROM model primary; label hardware editions clearly. Resources
continues to inspect a single primary handheld and its exactly associated box.
Explicit private import metadata groups visual editions; never use fuzzy titles
or change ROM/launch bindings to obtain the alternate model. Modern Zelda and
tabletop DK Jr may now be imported as explicitly labelled visual alternates,
not as exact ROM matches. Missing exact hardware remains missing in the census.
New supplied visual alternates can join those groups through local import data
without duplicating library cards or changing application code. With one usable
model, preserve the existing single view; missing optional alternates must not
hide the exact primary. At Thor's 1240x1080 lower display, both models and their
edition labels fit without overlap or clipping. Retain per-model gestures,
folding/hood animation, gentle wobble, Reduced Motion and lifecycle handling.
Aggregate readiness only after every displayed model has a successful GPU frame;
stale selection callbacks must not complete a different game's preview.
Verify actual private alternate imports, exact identity separation, single grid
and Resource views, paired lower preview, selection changes and affected native
hinges/layout. Deliver this bounded S25 change in one normal signed 1.9.23 release
with independent public-package and installed Thor verification. S25 remains the
sole ACTIVE stage. The box status question does not reopen the broader cinematic
unboxing work: supplied flap opening is delivered; handheld extraction is pending
under the existing S25 criteria and review boundary.

Owner G&W expansion, 2026-10-20 (already authorized): review
`gamewatch-models-update.zip` and `gamewatch-models (1).zip`, preserve both
originals and provenance, and integrate their supplied matching assets privately.
S25 remains the sole ACTIVE stage. Exact hardware mapping must include the new
handhelds without borrowing a model for an unrelated series or ROM edition;
preserve the already corrected DK II/Mario controls. Apply the supplied Fire and
New Wide Screen SMB corrections. Modern Zelda and unmatched tabletop hardware
remain unassigned; a Crystal SMB model does not replace New Wide Screen SMB.
Put each of the eight associated opening boxes in the matching game's Box
resource view, separate from its Console/handheld view. The default G&W resource
view remains its handheld. Box inspection uses the supplied textures and hinges,
drag/pinch, controller rotation/zoom/open/reset and Reduced Motion; no fabricated
cartridge extraction, missing packaging or generic substitution is introduced.
Validate actual converted geometry, textures, identity and articulated poses;
verify new/changed model families and box opening through the signed Thor app.
Reuse unchanged GBA and earlier G&W evidence rather than repeat the ordinary
Top-25 or all-console sweep. Census the real current G&W ROM folder, distinguish
archive revisions from distinct hardware/game entries, and report exactly which
entries still lack a matching handheld; keep the detailed private inventory out
of the public repository. Deliver required app wiring in one normal signed
1.9.22 release with independent public APK/version/signature/source checks and
identical installed Thor package verification. Private models stay outside APKs.

Owner library selection parity correction: every enabled 3D game-library model
must use the same selection presentation as GBA, including Game & Watch. Share
the eight-second front-facing yaw sweep from -30 to +30 degrees, upright pose,
selected emphasis and soft radial halo fading to transparent before tile edges.
Unselected cards remain still without the halo; Reduced Motion keeps the selected
halo but disables ambient movement. Use one library presentation owner across
the current carton and handheld paths rather than independent motion/glow logic.
Do not change viewer touch/folding behavior or console-selector turntables.
Verify selection changes and Reduced Motion on the affected host paths, then
inspect G&W plus the unchanged GBA reference on Thor. Do not repeat ROM/model
sweeps. Deliver the correction as normal signed release 1.9.21 with independent
public-package and installed-package verification. This remains ACTIVE S25.

Owner G&W corrections: register DK II and Mario Bros. raised controls with their
original faceplate artwork. Turntable motion is exclusive to the console
selector. Per-game handheld previews and the selected library tile use gentle
wobble, with touch rotation/pinch retained in the viewer; nonselected cards are
static and Reduced Motion disables ambient movement. The library uses the exact
per-ROM handheld, not a generic disc. Folding-device manual rotation must stay
centred on its current visible pose, not the combined open/closed swept bounds.
Verify corrected controls, subdued motion and centred touch rotation on Thor.

Owner next-console direction, 2026-10-20: finish the remaining GBA special
housing checks, then integrate the supplied Game & Watch collection within S25,
before Game Boy. Each matching game is its own physical handheld: show that
handheld in the medium/cartridge position and interactive resource viewer,
retaining the existing selection, touch rotation/pinch, focus isolation and
secondary-display lifecycle. Do not fabricate a removable cartridge or carton
extraction for an integrated handheld. Preserve available manual/gallery paths.
Use the supplied `rom-model-map.json` exact MAME set basenames and explicit,
verified No-Intro release aliases from the real collection, not fuzzy titles:
13 sets map to 13 models; modern Zelda and tabletop Donkey Kong Jr. are not
automatically assigned to similarly named classic sets. Missing/unmapped assets
retain the honest existing fallback. Import user assets privately, with source
hashes/credits and bounded texture/geometry validation; do not bundle them in the
public APK. Verify upright framing/materials and real touch interaction, plus
actual Open/Close behavior on the four supplied folding models where supported.
Record model-specific results in S25_VERIFIED_MODELS.md; supplied browser QA is
input evidence, not R-Shop/Thor acceptance. GBA completion precedes G&W
implementation; S25 remains the sole ACTIVE stage. No repeated GBA Top-25 sweep.
The requested GBA/G&W outcome includes a normal published release and independent
delivery verification under the owner's 2026-10-20 standing instructions. Complete
the requested integration/native checks before publication; preserve private
model imports outside the public APK. The signed CI artifact alone is not delivery.

Search blocker during GBA closure: an empty Library search must settle normally
and a later matching query must execute without reopening the route. Preserve
the user's saved filters and release preferences; a filter-excluded result is
not evidence of a missing ROM. Resolve this prerequisite in ACTIVE S25 without
expanding to another console or repeating the Top 25.

Owner GBA closure scope: fix the observed cover-to-scene gap and perform targeted
native checks for the supplied Boktai and US Yoshi special housings, fitted
holders, extraction and isolated inspection. Reuse unchanged ordinary/Twisted
evidence. Do not repeat the Top 25: select only games exercising changed or
special features. The decoded cover must remain present while classified panels
and the actual GPU scene prepare; no timer may admit the handoff. Preserve the
blue corrected Sapphire front and existing no-art fallback. S25 remains the only
ACTIVE stage; do not begin Game Boy implementation before this checkpoint.

Owner colour-cast decision: retain LaunchBox priority for replacement English
faces, but estimate and reverse their global colour cast against the original
matching cover. Dominant colour anchors the correction; corroborate it with
other corresponding colours and apply one consistent transform to the whole
replacement, not a selective purple-to-blue repaint. Perform this in collection,
not mesh tinting or per-frame rendering. Preserve both originals and record the
derived image's source/reference hashes and transform. Do not apply unverified
corrections to unrelated/different artwork. Sapphire is the targeted acceptance:
LaunchBox detail/text retained, blue palette matches the existing packaging,
and the same corrected front is used before and during the 3D animation. No
repetitive full-ROM sweep or new console is part of this correction. This
supersedes replacing LaunchBox outright in the following earlier clarification.

Owner clarification: Sapphire's existing blue English front is the desired
artwork because it matches the remaining blue box faces, cartridge and booklet.
Do not make the purple LaunchBox front consistent merely to hide the handoff.
Correct the composite's source selection so the desired blue front survives
preparation and the 3D animation. English language alone does not make two
different scans interchangeable. Preserve provenance and the other actual faces.

Owner verification scope correction, 2026-10-19: stop the repetitive full-ROM
rendering sweep. The consistent ordinary-GBA behavior is sufficient for this
checkpoint; focus native verification on the supplied special cartridge and its
holder/extraction/inspection. Inspect Sapphire's visible colour discontinuity
between the English replacement front and the retained carton artwork. Preserve
English artwork and original remaining faces; fix the actual discontinuity,
not by reverting to Spanish or repeating the front on other faces. This supersedes
the full-24 native sweep below, not the underlying resource/model requirements.

Owner native library failure, 2026-10-19: an upper shelf saying "Model
unavailable" while the lower preview has the same game's resources is a rendering
or binding failure, not evidence of a missing asset. Trace the actual failed
boundary and verify the upper shelf through ordinary scrolling. Do not hide the
error by substituting flat art or claim the shelf passed from lower-screen proof.

Owner details-score correction, 2026-10-19: display ratings with one decimal
place, e.g. 83.789672... becomes 83.8. Preserve their current scale, provider
identity and underlying precision for ranking; this is a presentation change.

Owner selection-glow correction, 2026-10-19: keep the selected GBA box's warm
halo, but fade it fully to transparent inside every tile edge. No visibly clipped
rectangular glow. Preserve the model, face-bound badges, yaw and grid dimensions.

Owner inspection correction, 2026-10-19: hide every other tableau model during
focused cartridge, booklet or box inspection, including the zoom/rotate/return
transition. Exclude hidden parts from touch targets as well as both opaque and
transmissive rendering passes. Restore all available models only on returning
to the overview; do not let the anchored box move visibly behind the cartridge.
The owner supplied `gba-special-models.zip`: integrate its international Twisted,
Boktai and US Yoshi housings with their matching fitted inserts. Preserve actual
regional limitations rather than borrowing these moulds for unsupported editions.

Owner GBA closure request, 2026-10-19: finish the current GBA acceptance before
moving to Game Boy. Validate the actual 24 distinct ranked entries against the
current signed models/animation, real game labels, available manuals and merged
gallery; do not invent a 25th title or substitute an older generic-model pass.
Reconcile commercial shell/region/edition mappings with the acquired geometry.
The ranked WarioWare: Twisted! entry requires its actual enlarged sensor housing,
not the standard hollow shell recolored to imply matching geometry. Retain an
explicit missing-model blocker if no appropriate asset can be acquired; this must
not prevent checking the remaining actual GBA workflows. Preserve existing data,
settings and cache; no next-console implementation or unrequested ROM launch.

Owner booklet focus correction, 2026-10-19: when the booklet zooms into
inspection, progressively open its real hinge to a small 18-degree glimpse.
The owner rejected the earlier 40-degree opening: the two-page construction
looks unnatural that far open. This supersedes the former 30-45-degree target;
do not add artificial page layers to retain that rejected angle.
Keep it closed during extraction and the resting tableau; close it on returning
to overview. Do not open the carton while inspecting the booklet. Double-tap
still opens the full spread and enters the reader; avoid snapping the ajar
booklet closed at that route handoff. Verify the actual model on Thor.

Owner readability correction, 2026-10-19: library cartons must remain upright
(zero forward pitch and roll), including selected motion and Reduced Motion.
The forward lean makes bottom artwork/badges tiring to read. Retain the selected
side-to-side yaw sweep, stationary unselected yaw, halo and face-bound badges.
This supersedes the earlier top-edge-revealing shelf pitch requirement; actual
mesh depth remains visible through the angled sides. Verify on Thor.

Owner selected-box refinement, 2026-10-19: only the selected library carton
gently sweeps its yaw from -30 degrees through the front to +30 degrees and back,
showing both physical sides. Retain the halo, front-bound badges and unselected
angled still pose. Reduced Motion retains a steady selected pose and halo.

Owner console camera refinement, 2026-10-19: the rotating GBA hardware preview
must use a near-object-level default camera, not the steep overhead inspection
angle. Keep a slight elevation for depth, upright-axis rotation, gesture pitch/
zoom and five-second idle rotation resume. Apply the same default when a model
changes, without overwriting an active user's inspected pose. Verify the actual
GBA hardware on Thor; this remains the existing S25 pilot, not broader S27 work.

Owner GBA selection/booklet refinement, 2026-10-19: within ACTIVE S25 restore
the shared red console-selection backdrop on the ROM library, including pending
states. Mark the selected GBA carton with a soft red/warm halo behind its body
and a gentle continuous wobble; unselected cartons remain still. Preserve the
four-column grid, front-bound badges, captions, controller/touch selection and
real mesh depth. Reduced Motion keeps the halo and a steady selected pose.

Double-tap the booklet opens its first inside spread (PDF pages 2 and 3 when
available), then smoothly frames the left page and blends to the full-screen
reader showing that same page, not the cover. Wait for actual model/page
readiness, not an arbitrary loading delay. Reuse the supplied booklet's hinge
and the collected PDF page images, with no fabricated pages. Preserve paging,
pinch zoom, controller access, cancellation on selection/lifecycle/navigation,
and return to model inspection. Reduced Motion enters the same reader page
without the camera motion. Verify both the preview and Resources entry paths,
actual red/focus appearance and booklet handoff on Thor before owner review.

Owner GBA reopening regression, 2026-10-19: normal app reopen with its Android
process retained must load the cached collection, including after activity/engine
recreation and interrupted projection work. A force-stop launch alone does not
verify this path. Pending placeholders must use the same four-column dual-screen
layout as the loaded grid. Resolve the actual non-completing dependency; do not
add a timeout, force a remote refresh or clear data to bypass it. These are current
S25 acceptance blockers, superseding the earlier bounded-entry pass where affected.

Reopening implementation constraint: explicitly recover abandoned foreground
SQLite transactions in release mode, not just debug. Close the destroyed native
engine's actual connections and reject its queued requests; rollback alone must
not resume its abandoned queue on the next engine. Serialize native open/close
acknowledgements so a new open cannot enter a retiring sqflite worker pool.
End an acquired transaction on its owning SQL worker before closing its native
handle; Android pool close alone need not release an in-use connection.
Claim foreground database ownership during new Activity setup, not only old
Activity destruction: Android can resume the replacement before destroying the
previous Activity. Late destruction must not clear the replacement's ownership.
Headless save/cache passes
must own separate connections and close them after joined completion/cancellation,
before their engines are destroyed. Foreground recovery must never roll back or
close an active headless pass. Verify an interruption during real projection work,
then retained-process reopening with the existing cache and no catalogue refresh.

Owner GBA cache/presentation correction, 2026-10-19 (already authorized): keep
S25 ACTIVE. Cached console browsing must not await recovery of unrelated consoles
or refetch an unchanged catalogue on entry. Scope recovery to the requested
console while retaining exact binding/integrity checks; unchanged publication
must not clear a usable grid. Cover-only consumers must not load screenshots,
labels or manuals, and the unboxing gate resolves only its required panels/pages.
Retain the secondary presentation during the explicit console-selection -> ROM
grid handoff, replacing its payload without exposing Cocoon. Preserve dismissal
for unrelated navigation, application backgrounding and emulator/companion launch.

For the GBA grid replace square cover/overlay tiles with static, closed textured
3D cartons, retaining the 4x2 layout on Thor and the existing title underneath.
The shelf pose must visibly expose real carton depth (side and top), not read as
a flat cover; the owner's screenshot rejected the near-front pose on 2026-10-19.
Remove the duplicate white title and square card chrome. Place the score at the
box's upper-right and cloud/local status at its lower-right, in the box's front
artwork coordinates. Keep badges readable and the selected box clearly focused.
During the lower-screen animation show score bottom-left and availability
bottom-right, anchored to that display; do not put these badges over Resources.
Use the current red theme, real per-game panels and controller selection. Do not
start a cinematic on every grid tile or fetch the full gallery for each box.
Other consoles retain their current tiles until their own validated adaptations.
Verify cold/warm GBA entry, unchanged-refresh stability, continuous secondary
ownership, box/badge layout and selected unboxing together on Thor using the
GitHub-signed candidate. No cache clearing, collection restart or other-console
work is implied. Pause for owner GBA review after the integrated correction.

Owner motion polish, 2026-10-19: the waiting front cover and the initial closed
3D front must share framing and orientation, then smoothly frame out into the
unboxing scene, without a size/pose jump. After clearing the right opening, the
booklet follows one continuous sweep/turn onto its resting plane instead of
separate forward, spread and lowering transitions. Preserve sequential extraction,
upright printing, the retained semicircle and gesture inspection.

Owner extraction clarification, 2026-10-19: do not withdraw the booklet and
cartridge simultaneously. Extract and settle the cartridge first, then withdraw
the booklet through the same right-hand opening. Keep the carton open until the
booklet clears it, then close it into the retained semicircle. A missing booklet
does not add an empty second extraction phase.

Owner resting-layout clarification, 2026-10-19: arrange the three objects in a
shallow semicircle, with the upright box at the rear centre and the cartridge
and booklet lying horizontally toward the front-left and front-right, angled
inward. They share a supporting plane; a slight lean is not lying down. Elevate
the overview camera so their printed faces remain visible. Preserve the right-hand
opening, upright box artwork, tap inspection and booklet-reader return.

Owner three-object GBA acceptance, 2026-10-18: supersede the departing-box / lone
focused-cartridge endpoint below. Extract both the cartridge and collected
booklet through the actual right-hand opening; arrange the retained carton centrally,
cartridge lying left and booklet lying right. Tap an object to bring it forward
for gesture rotation/zoom. Pinching sufficiently back out returns to the arranged
three-object view. Double-tap the booklet enters the full-screen manual reader;
Back restores its inspected 3D state. Preserve controller access without adding
visible model control rows, lifecycle/selection cancellation and Reduced Motion.
Verify the real GBA workflow, then stop for owner review before other consoles.
Absent manuals remain honestly unavailable; do not fabricate a booklet's pages.

Owner viewer expansion, 2026-10-18: Resources must fill the available display,
without the surrounding game title/platform header or preview bottom bar. Keep
that chrome on the ordinary 3D preview, not the resource reader/gallery. Manual
Read mode and images/trailers use the whole viewer canvas with compact overlay
section/close navigation, a small page indicator or the shared media carousel.
Do not reserve large header/footer bands or cover the page with long gesture
instructions. Preserve paging, pinch zoom, playback and controller navigation on
both the secondary display and the single-display Resources route.

Owner corrective acceptance, 2026-10-18: the prior hold on the GBA cinematic is
now lifted. The selected-game preview must use the actual holder-enabled carton:
wait for resources, show it closed, open its flaps, then slide the box left while
the correctly seated cartridge emerges from its pocket, turns upright and gains
focus. Do not substitute the flat-cover slide or independent cartridge zoom for
this sequence. Preserve real depth/occlusion and cancel on selection/lifecycle
changes; Reduced Motion shows the settled cartridge without the sequence.
The clarified correction is a right-hand opening: rotate the incorrectly
oriented carton geometry ninety degrees, including its hinges and holder. Keep
the front/back artwork upright and route both contents out to the right. The
earlier assistant interpretation requiring a top opening was incorrect and is
superseded. Verify hinge, holder and extraction together against the visible front.
Sapphire must show translucent dyed plastic, not a nearly invisible housing with
a uniformly blue PCB. Preserve separate shell/board/opaque-label materials.

Non-English unfolded artwork remains usable as structural/side/flap evidence.
Use a complete suitable English or English-containing multilingual set first;
otherwise replace non-English front/back panels with matched English LaunchBox
art (then ScreenScraper) while retaining useful donor sides/flaps. This composite
policy applies across the collector, not only Sapphire. Never reject a donor
layout solely because its large panels need English substitution. Prefer the
local dump, then the public low-resolution .es image; no paid original required.
Retain per-panel source/language/region and composite provenance.

Resource inspection is gesture-first: no on-screen zoom/reset/rotate/open/play
button rows. Drag/pinch inspect models, double-tap opens/closes manuals/cases;
manual reading remains reachable by a hold gesture and controller action. Gallery
has one compact thumbnail carousel for all trailers and images, trailers first,
with previous/next buttons at its edges when the items overflow. Selecting a
trailer starts playback automatically at the saved volume; tapping the video
toggles play/pause. Selecting an image or leaving Gallery releases the player and
restores launcher audio ownership. Keep controller actions without visible model
control clutter. Verify the full ordinary preview -> Resources workflow on Thor.
These are current S25 acceptance blockers until verified; S25 alone stays ACTIVE.

Owner replacement carton, 2026-10-18: prefer `cardboard-box-prototype (1).zip`
for the GBA carton. Retain its separate cardboard cartridge holder and divider,
real thickness and flap hinges, fit the same per-game classified panels, and
exclude the embedded fitting cartridge/original printing from the reusable box.
Record its measured geometry and inferred physical dimensions separately. Keep
the resource inspector closed; the realistic cartridge extraction remains part
of the deliberately held cinematic, not an invitation to start that transition.

Owner-supplied GBA cartridge sources, 2026-10-18: evaluate the colored hollow
cartridge/PCB assembly in `Gameboy_Advance_Cartridge.zip` against the alternative
Super Mario World GLB. Preserve the originals and local-import provenance.
Use the separate shell/label/board assembly for the standard-shape clear/cloudy
variants when its native material/rendering checks pass. Keep the label opaque
and replace it with the selected game's artwork. Transmission/IOR must not be
silently discarded or called equivalent to ordinary alpha blending. The shared
approximate AGB-E05-01 board is illustrative, not exact per-title electronics.
This extends the existing S25 GBA work; it neither opens S27 nor the cinematic.

Owner GBA physical-variant extension, 2026-10-18: within S25's GBA pass, identify
commercial cartridges by game + region + edition, preserving standard dark-gray
shells and documented colors, clear versus cloudy plastic, two-tone front/back
and regional variants. Do not apply a base game's shell to a hack by title
substring. Different sensor/rumble moulds (Boktai, Twisted, Yoshi, Drill Dozer)
require actual matching geometry, not a standard cartridge recolor presented as
accurate. Track evidence, ambiguous editions, acquired models and native checks
in the existing verified-model ledger. Finish the current console-preview pilot
before its next integrated cartridge-variant workflow; S25 alone remains ACTIVE.

Owner console-preview interaction, 2026-10-18: slow rotation is the default,
with drag rotation and pinch zoom on the secondary-screen model, no control
buttons. Suspend automatic rotation on touch and resume from the inspected pose
after five seconds with no touch. This is an explicit presentation idle interval,
not an operation-completion timeout. Reduced Motion disables automatic rotation
but retains gesture inspection. Hide/background/disposal cancels idle work.

Owner viewer clarification, 2026-10-18: the Box resource inspector always shows
the closed carton, with rotation and zoom but no Open control. Retain the source
hinges for the later cinematic only; do not expose an open-box resting view.
This supersedes the preceding manual Open/Close explorer acceptance requirement.

Owner ordered extension, 2026-10-18: integrate the supplied updated rigged carton
first, then the supplied GBA hardware model on the secondary display while GBA
is selected on the main console-selection page. This moves the single GBA pilot
into ACTIVE S25; broader console-hardware coverage remains S27 NOT STARTED.
The preceding S27-only acquisition restriction is superseded for this pilot only.
Use `castlevania-carton-rigged (1).glb` as reusable game-independent cardboard
geometry, retaining real top-flap Open/Close motion and fitted per-game panels.
Verify its closed-model rotation and zoom before the deliberately held cinematic;
cartridge extraction remains part of that later box/medium sequence.
For the hardware pilot use `GameBoy_Advance-87e049f9 (1).glb`, retain its authored
GBA-family scene (including GBA SP and cartridge parts), preserve source materials
and orientation, and rotate slowly about its upright axis. Use one revolution
per 40 seconds; Reduced Motion holds a readable stationary pose. Render from
the existing secondary engine without stealing primary touch/controller focus.
Leaving console selection restores ordinary ROM preview ownership; hiding or
launching R-Shop suspends rotation and leaves the emulator/companion untouched.
Missing hardware imports retain the existing presentation, not a fake model.
Private source exports without a reuse grant remain local imports, not public
APK assets. Console asset replacement must not require an application rebuild.
Acceptance is the real GBA select -> visible correctly fitted textured hardware
-> slow rotation -> ROM browsing -> launch/hide lifecycle on Thor, plus affected
selection/focus/reduced-motion and source-integrity checks. It follows the real
rigged-carton resource workflow; do not start another ACTIVE implementation stage.

Owner booklet clarification, 2026-10-18: use the PDF's last collected page on
the booklet's outside back cover. Keep inside page artwork distinct from the
front cover; opening must not show mirrored outside printing. Both requested
exports are now locally supplied. Select/adapt the suitable booklet in S25;
preserve source identity and use a local-only converted import when no public
redistribution grant is established. The Nintendo DS and 3DS case links are
candidates for their later console pass, not accepted opening models.

Owner consolidated direction, 2026-10-18, supersedes the earlier S25-only source
priority: NintAndBox's acquired dump -> lower-resolution public .es resource only
when absent locally -> LaunchBox -> ScreenScraper. Prefer a suitable complete
English box; other-language originals take priority when multilingual. Actual
artwork/languages, not a Spanish website label, establish suitability. Apply this
across Nintendo systems whose real packaging supports it. Disc-era Wii/Wii U,
GameCube and DS/3DS/Switch normally use their era-appropriate case without an
invented cardboard outer box. Identify an actual matching case model before
substituting a generic one, preserving source, region and physical-layer evidence.
Implement reusable unfolded-panel assembly and tolerant fit; extend panel edge
colours where texture coverage is short instead of adding gray gaps or stretching
the whole sheet. Adapt the supplied Diskette box for cardboard and the pamphlet
model for manuals. The merged trailer-first gallery remains universal. Record
source acquisition, adaptation and native verification separately. The owner's
instruction to work through Nintendo applies; no artificial per-game approval
gate is added. Full cinematic implementation remains held for individual model
verification. S27 stays NOT STARTED.

Owner future-stage request, 2026-10-18: S27 adds console hardware models to the
console-selection page, not to individual ROM packaging. Candidate reference:
https://sketchfab.com/3d-models/game-boy-original-box-packaging-7b800e49474d4da5a43be8f6ed4e02e9.
S27 is NOT STARTED. Establish console coverage, asset suitability and the existing
selection layout's touch/controller/performance contract when it becomes active;
do not replace console navigation or begin acquisition/implementation during S25.

Owner packaging-language clarification: inspect the actual panels, not a site's
Spanish-language label. Multilingual European packaging containing English is a
valid reviewed visual source; retain its source region/languages independently of
the ROM release. Do not require English repainting where the artwork is suitable.
Also evaluate the Extreme G N64 box and rotated Diskette box as reusable cardboard
geometry candidates; listing/acquisition is not native model verification.

Current execution: S25 is ACTIVE for the owner's shared gallery and packaging
correction. Gallery is one ordered media sequence, all trailers first, followed
by images, with one touch/controller selector and retained volume/music lifecycle.
This applies to every game and console, not a title-specific branch. Classified
unfolded scans must feed all available distinct outer-box panels into the existing
collector/import/Drive/viewer path. Repeat a spine only for genuinely missing
panels. Reviewed layout recipes bind console, game, source digest, crop, rotation
and source region; English-edition reconstruction retains the selected front/back
and records donor-region provenance without claiming an original regional scan.
Use preserved NintAndBox scans rather than purchasing duplicate full-size art.
Evaluate Brochure book 01 and Manuals & Gum for replaceable page textures, opening
geometry, acquisition and reuse suitability; static listings alone do not prove
an integrated/animated booklet. Castlevania is a verification example, never
hardcoded application behavior. The full cinematic and next-console native
implementation remain outside this correction checkpoint.

Previous checkpoint, 2026-10-18: S25 was BLOCKED at the corrected GBA owner-review
stop. Public GitHub-signed 1.9.19/code 35 is installed and Castlevania's closed
six-face box, manual fit, gallery and trailer have been checked on Thor. No next
console or cinematic begins before owner review. This is not full S25 completion.

Owner feedback that resumed this stage, 2026-10-18, limited work to the GBA
resource explorer corrections. The box must be one closed six-face object;
reuse the available spine for all four narrow faces when distinct panels are
absent. Remove the GBA Case tab until a real distinct case is integrated. Fit
manual artwork to its booklet without added gray bands. Gallery contains only
screenshots/art and selectable trailers, not packaging or cartridge labels.
Resources must acknowledge opening immediately and contain loading failures.
Investigate the reported crash without claiming an unidentified crash fixed.
The owner permits reconstructed packaging using the acquired NintAndBox layout
and existing English panels; retain source/projection provenance rather than
calling a composite an original regional scan. No paid site downloads are needed
for resources already in the preserved archive. No next console or cinematic is
authorized before the corrected GBA review checkpoint.

Previous execution checkpoint, 2026-10-18: S25 was **BLOCKED** at the owner's expressly
requested first-console review stop. GitHub-signed public 1.9.18 is installed on
Thor; the 24-game GBA explorer and classified Drive publication have passed their
recorded checks. The owner must inspect GBA before another console's native
implementation or the cinematic proceeds. This is not overall S25 acceptance;
the remaining criteria are retained in S25_VERIFIED_MODELS.md. No later stage is
ACTIVE. Earlier ACTIVE statements below describe the preceding execution state.

Owner model-acquisition priority, 2026-10-18: work through Nintendo portables
first: GBA, GB/GBC, DS/DSi, 3DS, Switch and Game & Watch. Game & Watch uses
the handheld device, not an invented removable cartridge. Browser acquisition is authorized
where a model lacks a standard download button. Preserve acquired originals,
source/export provenance and the distinction between acquired, adapted and
native-verified models. This source work does not bypass the existing GBA
device-review checkpoint or authorize the automatic cinematic transition.
GBA's acquired cartridge/protector has separate base/lid geometry but no rig;
do not describe the opening animation or replacement labels as verified yet.

Owner request-limit clarification, 2026-10-18: extra resource acquisition must
respect provider request rates, daily budgets, concurrency and throttling as
ordinary metadata collection does. This includes the desktop packaging helper,
not only the Android queue. Reuse verified cached bodies without API requests;
unknown limits are not unlimited and throttling must not cause a retry burst.
Keep desktop and Android provider collection sequential rather than running
separate consumers against the same account at the same time.

Owner console-by-console collection checkpoint, 2026-10-17: within ACTIVE S25,
extend the existing collector to acquire the extra packaging/manual/gallery
resources and publish classified, edition-bound content to the configured private
Google Drive metadata tree. Start with Nintendo, using the already acquired
NintAndBox source where compatible. First console is GBA. Collect its actual
Top 25 distinct eligible games (or the smaller real eligible set), never a
resource-convenient substitute or duplicate regional ranks. Adapt the generic
box/case geometry and face mappings where no specific model exists, then verify
the complete collector -> Drive -> cache -> visible resource explorer workflow
for that console. Preserve resource role, source, edition, region and integrity;
report genuinely unavailable resources without fabricated original scans.
Deploy the verified one-console update through the existing GitHub signing path,
then pause and ask the owner to inspect it on Thor before beginning another
console. This is an expressly authorized review/deployment checkpoint, not full
S25 completion. Do not implement the automatic cinematic transition in this pass.

Owner inspection correction, 2026-10-17: handwritten missing-art disc titles follow
upper circular arcs around the CD hole or UMD badge (not a rectangular paragraph),
with additional arcs for long titles, and use the cartridge label area readably,
including narrow/tall labels. Do not move or modify real cartridge artwork to
achieve this. Verify representative disc and cartridge layouts on Thor as part
of the current S25 individual-resource checkpoint.

Owner S25 implementation/checkpoint revision, 2026-10-17: implement the generic
edition-bound packaging/resource explorer first and verify each console's final
model path, not just candidate listings. Stop before implementing the full
cinematic transition. Maintain [S25_VERIFIED_MODELS.md](S25_VERIFIED_MODELS.md)
with exact final assets, orientation, material/reflections, fit, rotation/zoom,
opening/hinge support and actual renderer evidence. Unverified rows remain so.
S25 is ACTIVE; this checkpoint does not make the entire stage COMPLETE.

The eventual sequence is outer box sliding left, an internal case fitted inside
following out, rotation into the artwork orientation only once clear, natural
opening revealing instruction/medium positions, medium popping into focus, then
protector dissolving while zooming away and yielding to the background trailer.
Skip inapplicable physical layers; no fake opening of closed geometry. This
supersedes the earlier no-opening requirement for suitable opening-capable cases.
Implement and inspect explicit layer/pose/hinge controls now, not that automatic
timeline. Retain S24's current reveal until the cinematic work is resumed.
The independent explorer provides box, case/cover, cartridge/disc, manual/booklet
(3D plus read mode) and artwork/trailer gallery. Full animation acceptance stays
pending after the requested stop, with per-console verification required.

Current execution checkpoint: S24 is COMPLETE after the corrected GitHub-built
1.9.17/code 33 passed the actual Thor gallery for all 24 eligible ranked GBA games,
including rendered labels/covers, playing trailers at saved volume and the
readiness-gated reveal. Native motion/edge inspection and public-release versus
installed-byte verification also pass. Earlier receipt-only completion claims
remain superseded, not reused as this proof. Expanded S25 is now ACTIVE;
the unchanged regional-filter evidence (historically numbered S26) remains
applicable. The wider Nintendo
collection is an ongoing durable product job, not completed-scrape evidence.

Owner execution order, 2026-10-17: finish S24 and its verified delivery/cleanup
handoff first. Evaluate the best S25 implementation from the supplied sources
afterward, before implementing that gallery. The source/coverage review is
recorded in [S25_PACKAGING_COVERAGE.md](S25_PACKAGING_COVERAGE.md); candidate
listings do not count as downloaded, integrated or native-verified assets.
Support Box -> Cover -> Cartridge where those distinct physical layers exist;
do not require fictitious packaging or complete scans for every console.

Owner S25 pre-plan direction, 2026-10-17: evaluate NintAndBox coverage/access/
format limits, sources for other manufacturers (including The Cover Project),
and one simple resizable outer-box model with per-console/edition dimensions and
surface mappings. Protective cases are a separate family, including the supplied
Switch case; do not invent an outer box for ordinary case-only presentations.
Maintain a checklist for every current platform, separating listed, byte-inspected,
converted, integrated and native-verified resources. Evaluate extra resources,
especially readable manuals and an optional booklet layer in the package reveal;
this pre-plan does not require a complex opening/page-turning model for every game.
The owner separately authorizes downloading the complete NintAndBox package.
Latest storage clarification: keep reference/source material on E:, and upload
only final classified resources to private Google Drive, not the source archive.
Verify the archive and any admitted uploaded resources; preserve active metadata
and ROMs. Reference acquisition is not normalized ingestion or S25 acceptance.
The full capability contract and ordered S25 execution plan are in the coverage
document above. Defining that plan does not depend on finishing the archive
download; source-byte inspection is implementation work, not a planning gate.

Owner future S26 objective, 2026-10-17: evaluate G-Shop rebranding and removal
of the original remote R-Shop server and standalone local-only collection modes.
Keep the Drive-backed product and our existing local downloads/offline operation,
caches, save backups, imported resources, metadata services and emulator support.
This replaces the future stage's name/scope, not the already verified REGION-01
behavior formerly numbered S26. New S26 is NOT STARTED; evaluate its migration,
update/authentication and retained-integration boundaries after S25 planning.
No application identity, repository, Drive-root, configuration or source deletion
is authorized merely by recording this evaluation request.

Owner acceptance reaffirmation, 2026-10-17: do not replace the GBA Top 25 gate
with a subset chosen because its resources already resolve. Verify the actual
ranked distinct games, selected release, correct box, real cartridge label on the
model, trailer and audio through the installed Thor browsing path. Inventory or
decoder success alone is not rendered-label evidence. Required missing resources
and failures keep S24 open; no invented entry or borrowed score fills a position.

Owner rendering correction, 2026-10-17: hold the decoded cover stationary until
the selected game's image resources, actual label/model frame and enabled trailer
are ready. Then slide the cover fully left over 1.5 seconds while restoring normal
cartridge zoom. This replaces the earlier 600 ms hold / 1.8 second slide and the
cache-hit-only reveal rule; readiness is event-driven, not a fixed wait. Ordinary
unchanged snapshots must not discard decoded labels or GPU textures. Existing
collections open from saved data without a startup bulk catalogue refresh; manual
Sync remains scoped. In this same preview correction, show the existing IGDB mark
and a one-decimal 0–10 score at the card's top-left, with the same vertical extent
as the top-right availability icon. Keep full provenance in semantics/tooltip and
leave stored scores and ranking eligibility unchanged.

Owner startup clarification, 2026-10-17: replace automatic bulk sync with a
five-second informational message in the existing progress area. Collection age
uses the oldest successful console refresh; any never-refreshed console makes
whole-collection age unknown. A noninteractive read-only root timestamp/version
check may show an updates-available hint for five seconds, never trigger sync or
block browsing. Unchanged root metadata is not proof of unchanged nested files;
offline/authentication failure must preserve cached browsing without a prompt.
This also excludes automatic whole-library metadata pulls on startup/resume.
Local backup publication/recovery remains automatic and does not traverse the
remote collection or re-project unchanged local facts. Explicit metadata Sync
still pulls remote updates. While selected media loads, reuse its mounted cover;
if no cover is resolved yet, show loading instead of an unfinished cartridge.

Owner visual refinement, 2026-10-17: add a restrained cover wobble and shallow
box-depth/perspective effect to the existing hold/reveal, preserving readable
artwork, readiness-driven start, the 1.5-second slide and Reduced Motion behavior.
The secondary preview's sliding cover must reach the display edge rather than
being clipped at its horizontal content padding. This is part of the current S24
correction, not a new viewer or stage. After that fix, investigate ScreenScraper's
actual front/back/spine/full-box texture fields and availability in retained
records for reconstructing a genuine textured box. A pre-rendered box image is
not a rotatable model; absent artwork must not be fabricated. This investigation
does not by itself authorize replacing the renderer with a new 3D-box pipeline.

Owner S25 planning extension, 2026-10-17: expand the next preview stage to an
interactive media gallery. Remove the per-game media-download button, preserving
central collection/scraping and automatic selected-resource caching. Replace the
single preview-model presentation with compact Box, Cartridge and Media modes.
Box and Cartridge expose touch/controller rotation and zoom; Media presents
available screenshots and trailers with the existing audio behavior. Use real
same-edition box faces/textures when available; a static box-3D image does not
provide unseen faces. Keep manufacturer/library browsing focus, companion/display
ownership, the red theme, icon/section navigation and L1/R1 mode switching.
The previous PREVIEW-START-01 startup behavior remains a satisfied requirement;
these new S25 criteria were recorded while S24 alone was ACTIVE. Record this
requested plan now; do not fold an unfinished interactive viewer into the current
S24 correction/publication scope or claim the expanded S25 is COMPLETE.

Owner best-effort box clarification, 2026-10-17: permit full box rotation and zoom
even when only front/back/one spine are scanned. This supersedes the earlier
bounded-axis instruction. Use verified original faces where available; fill the
opposite spine, top and bottom with simple colour-matched generic box material
by default. Reuse of an available spine is also authorized when it looks coherent,
but do not require repeated text/barcodes on every edge. These are reconstructed
fallback faces, not evidence of additional original scans. Preserve that distinction
in per-face provenance. Missing extra faces must not block the best-effort box
viewer or require a six-scan set. Verify real-face placement, generic missing-face
rendering, unrestricted rotation and zoom for touch/controller input.

Owner S25 geometry clarification, 2026-10-17: the supplied reference is a plastic
display case, not a requirement to reconstruct an original cardboard retail box.
Use a CD-style plastic case model adapted to the actual front/back artwork's
aspect ratio, with depth derived from a compatible spine when available and a
coherent generic depth otherwise. Do not fit dimensions to the entire unfolded
spread or stretch artwork to a fixed CD square. Front/back/spine texture the
corresponding faces; remaining edges use plain plastic with a visible case-opening
divider/seam separating the two halves and a defined hinge section, not a solid
featureless block. This requests modeled case structure, not an opening animation.
Preserve scan layout and regional/edition matching. The viewer is a display-case
presentation, not a claim that every platform's original packaging used this case. Verify aspect, face
placement, plastic material, full rotation and zoom in S25.

Owner S25 box-source extension, 2026-10-17: use LaunchBox Games Database as
the preferred source of verified box faces for S25's interactive reconstructed
boxes, with ScreenScraper as fallback. This is S25-only: do not migrate scoring,
general metadata, cartridge labels, trailers or S24's current collection/build.
Bind LaunchBox's platform/game ID to the existing verified game identity and
selected release; regional alternatives are not additional physical faces.
The supplied record also has two Japan-labelled spine images. Do not assume
they are duplicates or different faces: verify their actual physical face and
packaging variant before assigning geometry or unlocking a rotation direction.
Prefer one consistent same-edition/region LaunchBox face set. If it is incomplete,
use a verified equivalent ScreenScraper set or fill a missing face only when its
edition/region and packaging compatibility are established. Do not combine
incompatible regional designs or treat a pre-rendered Box - 3D PNG as geometry.
Retain per-face source ID, role, region, URL and integrity/provenance in the
existing typed resource records and Drive-backed cache. Keep reconstructed/fanart
categories distinct from original artwork. Reuse existing collection, matching
and cache mechanisms rather than introducing a general provider framework.
At S25 entry, verify the current public metadata/image access path end-to-end,
then render the supplied 007: Everything or Nothing GBA example and the required
ranked GBA sample. Verify primary selection, absent/incomplete LaunchBox fallback,
edition consistency, original/fallback face placement, full rotation, zoom and offline reuse.
Do not claim universal six-face coverage from this one game's regional images.
The public Metadata.zip endpoint is a candidate index, not evidence that image
URL extraction or the integrated Android workflow is already implemented.

Owner publication correction, 2026-10-17: use GitHub to build and sign the public
update with the existing production identity. Preserve the local imported media,
accounts and settings. A signed CI artifact is not a release: publish only after
the required real-device acceptance checks, then verify the released artifact and
the installed Thor package. No automatic release on intermediate source pushes.

Owner acceptance clarification, 2026-10-17: finish S24, then implement and
validate S25 and S26. The real integrated acceptance sample is GBA's Top 25
distinct ranked games, with correct box art, cartridge labels rendered on the
physical-media model, and working trailers/audio. Regional releases of one game
occupy one Top position, never several. Retain honest missing-resource reporting;
missing required sample resources do not constitute a passing integration test.
This adds the explicit GBA sample without removing the existing Nintendo-wide
collection, cache lifecycle, preservation and deployment requirements.

## Current authorized extension — dual-screen preview and acquisition add-ons

Owner collection-filter extension, 2026-10-17: REGION-01 adds a persisted ordered
release-region preference, initially EUR -> USA -> JPN, to collection settings.
Commercial collections show the first available matching release of each
verified canonical game, with a Show all versions option. The rule does not
apply to Hacks or Patches. It is a presentation preference, not deletion,
re-download, metadata rematching or a change to the Top-25 retention policy.
This complete collection-filter outcome was historically numbered S26 and is
COMPLETE. Its acceptance contract remains in the extension document; the owner's
new G-Shop S26 objective does not remove or reopen the verified filter.

The owner approved implementation on 2026-10-16. The authoritative
[PREVIEW_ACQUISITION_SPECIFICATION.md](PREVIEW_ACQUISITION_SPECIFICATION.md)
defines S22 dual-screen browsing/gameplay media and the following S23 general
website acquisition integration based on LolSuite Manager. The owner subsequently
requested the R22 Thor production update and approved S24's separate Drive-backed
metadata library with a configurable 2 GiB local media-cache default. S22 and R22
are COMPLETE; S23 is NOT STARTED and S24 is COMPLETE. Expanded S25 is ACTIVE;
the new G-Shop S26 is NOT STARTED. Historical startup/filter acceptance is preserved.
Preserve all prior
data/authentication/launch/companion contracts.
Implementation and scoped native verification are authorized; a new public
release is not implied.

Owner delivery extension, 2026-10-16: after S24 verification, deploy the update
in place to Thor, clean task-generated temporary files and verified local media
copies, then trigger Nintendo-wide resource collection and verify representative
box, cartridge and trailer rendering. Preserve cloud masters, text, ROMs, saves,
API configuration and imported Socket assets. No new public release is requested.

Owner storage correction, 2026-10-16: the visible Drive metadata tree is normalized
by console and game/edition: `console/game-name/resource-type.extension` (box,
cartridge/disc label, numbered screenshots, trailer and metadata). A mixed,
hash-named artwork directory is not the requested presentation. Keep exact role,
edition and digest provenance internally; do not substitute a screenshot or box
for a missing physical label. Missing/invalid resources stay absent. Demonstrate
one complete Nintendo console resource/rendering workflow before broadening the
collection pass; retain the remaining Nintendo-wide collection requirement.

Owner next-update extension, 2026-10-16: PREVIEW-START-01 initializes the secondary
display renderer when R-Shop starts, rather than on the first library selection,
to address the observed first-model delay. S25 owns diagnosis, implementation and
real cold-start verification. Preserve single-screen operation, companion ownership,
normal hide/launch behavior and display power policy. S25 is COMPLETE after S24;
it did not weaken the independent metadata/cache acceptance criteria.

Owner reset instruction, 2026-10-16: discard the previously collected media and
recollect with the normalized, role-correct collector instead of recycling or
archiving those resources. Preserve local matched records, ratings, tags, ROMs,
saves, credentials, settings and imported models. Remove the obsolete app-owned
Drive exports and local collected-media bodies/receipts; republish text from the
preserved local records and collect fresh resources without repeating matching.
This explicitly supersedes preservation/recycling of the old collected resources
for this reset, not ordinary cache eviction's cloud-recovery safeguards. Interrupted
reset must resume before publication, so old local media cannot be republished.

Owner presentation correction, 2026-10-16: manufacturer-strip overflow uses a
progressive transparency gradient at scrollable edges instead of a hard cut
through the Sony or other brand logo. Fade only edges with off-screen content;
keep fully fitting strips opaque and bring a controller-focused brand fully
inside the visible area. Use the same fading treatment at scrolling settings
content boundaries (General/Audio/Advanced/About, metadata, ROM cache and saves),
blending rows into the existing red background above the bottom controls. End
padding/scroll reachability must let the final row become fully readable. Verify
the constrained Thor layout during sync and the ordinary full-width layout. This
scoped correction joins the current S24 update.

## Current authorized extension — collection navigation and ROM patching

The owner authorized specification and implementation on 2026-10-15, followed
by scoped Google Drive ROM-folder reorganization if useful and documentation of
the required Hacks/Patches layout. [COLLECTION_PATCHES_SPECIFICATION.md](COLLECTION_PATCHES_SPECIFICATION.md)
is the authoritative extension for S16-S21 and is part of this specification.
It preserves the prior features and safety contracts except for its explicit
owner-authorized collection-folder moves and portable patch-recipe sharing.
The owner also requested evaluating btimofeev/UniPatcher for patching logic.
The subsequent S20 authorization permits agent-started scraping of up to the
Top 25 accepted ranked games per console, cartridge/box artwork verification,
and a README update from actual Thor screenshots, not full-collection scraping.
The owner additionally authorizes S21: a single encrypted full R-Shop migration
archive, including API credentials, imported on another device without repeating
feature setup. Required Android account consent and device permission grants
remain OS-owned; copying their old device-bound state is not a valid migration.
No new public release is implied by implementation authorization; normal real
device verification is authorized and must preserve the production state.

Owner release authorization, 2026-10-15: publish the verified 1.9.1/code 15
production update publicly on GitHub and install the independently downloaded
published APK on Thor in place. This supersedes the earlier device-only release
restriction for this update. Preserve package/signer, UID, configuration,
credentials, imported resources and user data; retain the standard APK filename.
Bind the published hash to its actual source and previous gated build evidence;
reuse the identical verified installed binary rather than rebuilding unchanged
code. Verify public asset availability, signature, installed equality and updater
tracking. Leave both displays off. No new scrape, bulk sync or ROM/save operation.

**QA-REVIEW-01 (QA1, owner-authorized 2026-10-15):** perform bounded QA reviews of
Drive/download ownership, save sync/managed cache, and metadata/library/settings
integration. Use at most one read-only reviewer at a time, with the inherited
main-agent model at Low effort; no reviewer builds, device changes or credentials.
Main verifies each concrete finding against reachable behavior and existing
requirements, implements confirmed defects with focused regression/integration
evidence, and reconciles all findings before closure. Do not turn speculative
edge cases, microoptimizations or new features into mandatory work. Preserve user
data, source boundaries, save conflict protection and the authorized deployment.
Commit/synchronize verified fixes. Public publication remains separately gated.

Owner deployment authorization, 2026-10-15: deploy the integrated S14/S15 changes
to the connected AYN Thor as an in-place signed production update (1.9.1/code 15).
Preserve package, signer, UID, configured sources/API credentials, imported Socket
resources and user data. Verify installed APK identity, startup and manufacturer
navigation/menu; leave both physical displays off afterward. This authorizes a
device update, not a new GitHub release or a new bulk sync/scrape/ROM operation.

### Owner additions — console sync progress and manufacturer navigation

**SYNC-UI-01 (S14):** Keep console completion in the existing sync popup and add
a second compact popup directly underneath for the current console. Show actual
processed/total games once the merged console inventory is known, with a bounded
progress bar. While Drive discovery or local listing has no known total, show the
actual phase and observed source-file count where available; never invent a game
denominator, count folders as games, or imply a whole-source scan belongs solely
to the current console. Updating games is not downloading ROMs or scraping.
Report progress from existing work, without a second traversal or per-game network
calls. Reset on console changes; clear on completion/cancellation/failure. Preserve
atomic catalogue/database publication, queue order and existing error handling.
Verify service-to-widget transitions, exact counts, empty consoles and supported
compact/landscape viewport fit. Progress must not report publication success before
the database transaction commits. No live release is authorized by this addition.

**BRAND-UI-01 (S15):** Add a top manufacturer selector to console browsing, using
proper transparent PNG brand logos, not text-only tabs or generated replacement
logos. Provide All plus brands represented by currently visible/configured systems
(Nintendo, Sony, Sega, Atari, etc.); do not add unsupported systems to populate a
brand. Use existing SystemModel.manufacturer membership in both carousel and grid.
Preserve the selected console when it remains in the chosen subset, otherwise
select the first available console; All restores the unfiltered configured set.
Keep library/dashboard access, existing sort, sync scope, red theme, readable logos,
accessible brand labels, focus and touch/controller navigation. Filters affect
browsing only, not source mappings, ROMs or sync scope. Record PNG provenance and
applicable notices. Verify subset/reset/selection and logo/layout behavior.
When a manufacturer is selected, offer `Sync manufacturer` in the normal menu;
refresh only its configured systems using the existing joined/cancellable sync
owner. Root/All keeps `Sync All` and has no manufacturer-only action. The filter
alone never initiates sync, and manufacturer sync preserves full source boundaries
and atomic catalogue publication rather than falsely narrowing shared Drive roots.

Owner S13 zoom refinement, 2026-10-15: while the box cover is present, fit the
physical media small enough to sit inside its apparent bounds. As the box slides
left, smoothly restore the media's normal selected-preview zoom in the same
animation. Apply this to flat and imported-3D modes without reshaping source
geometry. The cover must dominate the initial boxed composition, not permanently
shrink the final cartridge. Missing/loading/failed box art or reduced motion skips
the reveal and starts directly at normal media zoom. This is S13 behavior;
S12 source-model integration is its prerequisite, not concurrent implementation.

Owner stage/design direction, 2026-10-14: assign the original-APK importer to S13,
after S12's source-model integration. S13 also owns the focus reveal in BOTH flat
and imported-3D modes: show real box art first, visibly larger than the cartridge,
then slide it left completely outside the preview, revealing the cartridge behind
it. No box art means no reveal: missing/loading/failed covers show the cartridge
directly, never an animated placeholder. Reduced motion also skips the reveal.
Preserve the red background, box/physical-label roles, selection/launch identity,
one selected animated preview and existing touch/controller behavior. Default
flat mode and local APK import belong to S13; do not implement S13 concurrently
with an ACTIVE S12. The next public asset-free release requires S13 acceptance too.

Owner correction, 2026-10-14: the selected delivery mechanism is an in-app Socket
APK resource importer, like a game recomp importing its original ROM resources.
Use flat artwork by default. Settings offers an explicit local APK selection and
import; successful import makes the exact source 3D models/animations available.
Public source/releases contain our importer/renderer and factual format recipes,
not recovered Socket geometry, textures, scripts or the original APK. Read the
user-selected hash-bound 0.7 APK locally; validate source/content before activation,
preserve a prior valid import on cancellation/failure, and leave original APK,
ROMs, saves, metadata/authentication untouched. Do not require a laptop conversion
or a separately prepared model pack. Verify real Android import -> enable 3D ->
rendered source models, restart persistence, default flat behavior and absent
Socket assets in the actual published APK. This is now owned by S13 and supersedes revision 46's selected
private-release route; the empty private repository has no delivery role.

Owner publication scope change, 2026-10-14: use a private fork for the extracted
Socket assets, or require users to supply their own APK. The selected path for
this release is a private GitHub repository/release in the owner's account;
the existing public R-Shop fork remains unchanged and receives no extracted
Socket assets. Private delivery replaces public publication for this asset-bearing
release. Preserve upstream notices, the existing application ID/signing identity
and user data. An APK possession check is not treated as a public reuse licence.

Owner library-order direction, 2026-10-14: default console library browsing puts
up to the collection's Top 100 canonical games first in overall-score rank order,
then the remaining games alphabetically. Use however many eligible ranked games
exist; never pad a Top list, manufacture scores or trigger scraping from browsing.
Reuse the established canonical ranking, source/conflict policy and console scope.
Keep unrated/unbound entries in the alphabetical tail, preserve explicit filters
and manual shelf order, and offer the existing alternate sort controls. This is
S12 frontend behavior, not a download queue or change to Top 25 SD retention.

Owner objective, 2026-10-14: extract the cartridges, physical-media models,
materials/label placement and animations from the supplied Socket Launcher 0.7
for all currently supported consoles, integrate them in this fork, then publish
the next verified release. Do not substitute a representative subset or an
approximate independent shell for the requested extracted reference. Keep the
per-console ledger and exact source hashes, preserve existing ROM identities,
box-art/physical-label separation and the red theme. Use the established
verification, signing and public-release workflow after integrated acceptance.
Only S12 is ACTIVE; R3/publication depend on its completed reconciliation and the
owner's private-publication scope change above.

Owner missing-cover direction, 2026-10-14: when box art is missing/loading/failed,
the existing 2D physical-media fallback must also carry the game's handwritten
title label, with the same stable per-game readable color policy as the 3D label.
Do not replace an available box cover or mistake this labelled raster fallback
for 3D integration. Apply the fallback consistently to cover/card callers with a
known game identity/title; verify recovery to box art and independent game labels.

Owner coverage correction, 2026-10-14: inventory the supplied Socket 0.7 APK's
identifiable consoles and maintain the per-console integration ledger in
S12_FRONTEND_PROPOSAL.md before further rendering changes. GBA must use its
actual 3D cartridge with the edition's cartridge-label texture; the library
grid remains box art. Do not count a flat image or licensed fallback icon as
3D integration. The representative-only completion claim is superseded; S12
is ACTIVE until its applicable console integration and artwork-role criteria
are reconciled. Inventory does not authorize new non-selectable ROM systems
such as Xbox/Xbox 360 or Android-app support. Preserve the existing pipeline,
and do not require full scraping to close missing model integration.

Owner artwork correction, 2026-10-14: a cartridge/disc model must use the
corresponding physical-media label texture, not the game's box-cover image.
Keep box art in the existing cover/grid view. Use independently typed,
edition/region-bound cached support textures for 3D labels; a whole-cartridge
photograph is not a label texture. When that texture is missing, pending, failed
or unavailable offline, retain the handwritten title sticker on the same model.
Normal metadata/artwork refresh gathers these textures through the existing
shared cache; browsing must not trigger API requests or borrow another edition's
artwork. This corrects FRONTEND-01 within S12, not a new stage or full scrape gate.

Owner visual clarification, 2026-10-14: S12 retains R-Shop's red/dark theme
including its backgrounds, not only buttons and highlights. Socket's grey dotted
background is not the target design. Console colors and cover artwork must not
replace the red/dark background identity. FRONTEND-01 records the visual
acceptance requirement; this does not authorize a separate release.

Owner clarification, 2026-10-13: S12 modernizes R-Shop's existing frontend with
Socket-inspired main-screen 3D media, labels and animations; it does not replace
R-Shop. A bottom-screen presentation or coordinated two-display 3D scene is not
required. Preserve the existing S8 emulator/companion handoff independently.

Owner scope update, 2026-10-13: implement all 12 plan stages. This authorizes
S12's existing FRONTEND-01 contract after S10/S11; it does not open concurrent
implementation or authorize a release. Current execution state is maintained in
IMPLEMENTATION_STATUS.md; S0-S11 are COMPLETE and S12 is now ACTIVE.

Owner clarification, 2026-10-12: retained legacy ROMs are not a second library.
The corresponding Google Drive edition is authoritative. An identical retained
copy must be linked to that Drive identity and presented as its local residency,
not as a separate legacy game. If the retained copy is a different version of
the same established game/edition, install and verify the current Drive version
before removing the exact superseded local ROM. This explicitly authorizes that
replacement/removal; preserve saves, BIOS/settings and unrelated files. Do not
delete a matching Top-25 copy merely because installation ownership is absent,
or mistake a filename match for proof of the same game/edition. Complete the
Drive/local identity reconciliation through the existing comparison, installation
and removal boundaries. S10 verifies identity for its actual save workflows;
adopting every retained ROM is not an additional stage-acceptance prerequisite.
A verified current Drive download followed by exact superseded-copy removal is
also valid. This does not reopen exhaustive scraping or whole-SD cleanup.

Owner clarification, 2026-10-11: fresh metadata is a supported workflow, not a
requirement to scrape every ROM in the owner's collection. Neither S7 closure,
SD cleanup nor overall feature acceptance requires finishing saved job 76 or
exhaustive console/provider passes. Verify metadata behavior with representative
fresh requests and focused coverage; leave missing/ambiguous scores truthful.
Full-library scraping remains an optional user-selectable operation. This
clarification supersedes contrary exhaustive-scraping gates in older ledgers.

Immediate owner-directed SD cleanup, 2026-10-11: the owner explicitly ordered
removal of every ROM outside each console's existing Top-25 and confirmed the
Drive collection has not changed. For this one-time cleanup, use the existing
collection and current positive Top-25 keep-list rather than blocking deletion
on a new cloud traversal, repeated scrape, new per-file cloud comparison or
save-sync verification. Existing checksum comparisons remain recorded evidence,
not a prerequisite for every removal under this explicit directive. Preserve
actual Top-25 members, saves, emulator BIOS/settings and non-ROM data. A console
with no eligible ranked members retains no fabricated sample. Resolve exact
ROM paths (including their MSU game companions), verify unchanged local identities
at execution and journal exact removals. This operational override does not claim fresh cloud-stream proof,
save-backup completion, or completion of unrelated S7 acceptance criteria.

Status: implementation authorized on 2026-09-08; acceptance tracked in the ledger.
Upstream baseline: `AverageConsumer/R-Shop` at
`d615f87277617cbf3a12a6445b3c71d42cf72539`.

## 1. Objective and authorization

Turn R-Shop into an on-demand browser for a private cloud ROM library: inspect
games and their fresh metadata, install selected games locally for ordinary
emulator use, and remove owned local installations manually or through the
configured managed-cache policy without changing cloud originals or saves.
The primary target is an Android handheld with an
SD card (AYN Thor); existing R-Shop sources must remain usable.

The user authorized implementation after preparation with "go ahead then" on
2026-09-08. Implement and verify the two features through the staged plan.
Google and ScreenScraper access are entirely new setup; do not assume existing
credentials. Account consent remains user-controlled. Required live tests and a
fresh metadata pass are part of acceptance; no release is authorized. The user
also requested a final live SD-library migration retaining a small offline
sample: Top 25 games per console. That migration remains a one-time reviewed
operation; the separately authorized CACHE-01 now covers ongoing cache rotation.
Neither operation permits modifying the cloud archive.

Scope extension authorized on 2026-10-02: add S8 for per-ROM companion launching
on the Thor, with the ROM/emulator on the top display and its linked Android
application on the bottom display. Review Cocoon Launcher's source and reuse
terms when S8 starts; do not begin that implementation during earlier stages.

Scope extension authorized on 2026-10-04: add a final S9 visual-coverage audit
for every supported cartridge console and older floppy/tape/card formats. It is
not a prerequisite for earlier functional stages. Generate additional accurate
physical-media shapes as needed, using the established raster style, rather than
preemptively generating a complete console-art catalogue during S5.

Scope extension authorized on 2026-10-05: implement emulator save-backup sync
inside R-Shop, rather than relying on FolderSync's limited emulator coverage.
Add S10 after the existing stages; S7 remains the sole ACTIVE stage. Leave
FolderSync installed and its existing folder pairs/schedules unchanged. This
authorizes the separate SAVE-01 backup feature, not SD-card mirroring or writing
to the ROM archive. Actual backup setup and additional Google consent remain
explicit in the normal app workflow; no cloud backup is initiated by this spec.

Conditional handover authorized on 2026-10-07: once R-Shop's replacement save
sync satisfies SAVE-01's native backup/restore and installed-emulator coverage
criteria, uninstall the old device sync app (user calls it "Drive Sync"; identify
the actual package rather than assuming FolderSync) and stop/disable the laptop
scheduled task whose action invokes `sync-retrobat-saves.ps1`. This supersedes
the earlier keep-installed rule only at that verified handover. Until then,
preserve both mechanisms unchanged. Preserve saves, cloud backups, unrelated
tasks/apps and the laptop script; no ROM/SD mirroring is authorized.

Scope change authorized on 2026-10-07: indefinite accumulation of on-demand ROMs
conflicts with the user's anti-littering/SD-space objective. Add configurable
managed cache persistence and rotation to the existing Settings panel, including
a persistence time window, rotation queue and unified or per-console scope.
This explicitly supersedes the former exclusion of automatic ROM eviction,
subject to CACHE-01's ownership, recovery and protection safeguards. S11 owns this
feature after S10; S7 remains the sole ACTIVE stage. Its pending implementation
does not excuse or alter any S7 migration/recovery acceptance criterion.

User decisions incorporated:

- Shared metadata persistence and ES-DE integration (2026-10-05): keep expensive
  scraped facts and artwork in durable, user-selected shared storage, reusable
  without ES-DE being the main launcher. Refresh from the remote catalogue even
  when ROMs are absent locally, and keep compatible ES-DE metadata current.
  Credentials remain private; this does not authorize Drive writes, ROM stubs,
  importing old scores as fresh evidence, or changing ES-DE user settings.
- Google Drive and metadata expansion are the two features.
- Per-ROM dual-display companion launching is the additional S8 feature.
- Emulator-aware save/save-state backup is the additional S10 feature. ROM
  catalogue/download access remains read-only; narrowly scoped backup writes are
  a separate opt-in capability, never a general Drive write permission.
- Physical-media fallback selection (2026-10-04): use Systematic's colored
  `-content.png` raster icons from libretro/retroarch-assets, pinned to
  `b177f250e42948708e753d30809bd4dd9c0a2cdc`. Only game-media icons are selected,
  not console/controller icons or the theme's fonts/backgrounds/UI styling.
  Retain required source/creator attribution and the upstream CC BY 4.0 notice.
  Keep the existing S5 verification gates and final S9 coverage audit; selecting
  a theme is not evidence that its app integration or complete mapping passes.
- Use the supplied standard ScreenScraper account; do not require the user to
  obtain a developer account. Verify actual provider access rather than assuming
  missing developer fields alone prove that access is blocked.
- After provider-side application-authentication rejection was verified, the
  user authorized handling the legitimate fork API application request through
  the logged-in ScreenScraper account and updating the ignored local environment
  file when credentials are issued. Approval does not itself prove API access.
- A desktop PC, RomM server, or public Drive sharing link must not be required.
- Historical scraped metadata is outdated. Verify fresh metadata gathering;
  importing an old `gamelist.xml` is not a substitute. Exhaustive scraping of
  the owner's collection is not required.
- Reuse sourced review scores and add cover overlays; do not invent a new
  popularity/ranking formula. Include metadata-backed Top-N and content filters
  in the same implementation: the user's overlay suggestion was not an instruction
  to defer filters that naturally share the metadata foundation.
- Calculate Top-N dynamically from the overall game scores present in the user's
  current collection, not static curated lists or a provider's global catalogue.
  Top 25 means membership among that scope's best 25 games: calculate rank before
  tag/search/installed filters, then intersect. Do not backfill lower ranks.
- The ranking input must credibly reflect wider critical/community reception.
  Download counts, a handful of extreme votes or picking the highest available
  provider score do not establish that a title belongs in the Top.
- `T-Eng`, `Dub`, `Undub` and `Uncensor` are separate, combinable tags alongside
  `Hack`; none of them grants automatic extra membership outside a Top limit.
- Hacks and translations need correct identities and classification, not the
  original game's rating silently presented as their own.
- Cloud archival selection, browsing filters, and device residency are different
  policies. This work must not change existing archive/device Top lists.

## 2. Scope and architectural boundaries

Keep the upstream Flutter/Riverpod UI, source configuration, queue, and SQLite
cache. Add Google Drive through the normal Sources workflow, not a separate shop
or console catalogue. Introduce an independent metadata-provider layer usable by
Drive, local, Web, SMB, FTP, and RomM-backed games.

```text
Drive / existing file providers -> file catalogue -> game + edition identity
                                                        |
ScreenScraper / existing RomM adapter -> metadata store --+-> shared cards/details
                                                        |
selected files -> persistent transfer -> verification -> owned local installation
```

These are boundaries to implement, not a requirement for a service or class for
every box. Prefer small extensions of existing code where the contract permits.

### Core records

- `RemoteArtifact`: source/account identity, provider file ID, parent ID,
  display path/name, size, modification/version information, provider checksums,
  download capability. An expiring URL is not an identity.
- `GameIdentity` and `EditionIdentity`: canonical platform, game/provider IDs,
  release/region/language, content tags, base-game relationship when relevant,
  revision/patch identity, disc/bundle members, match evidence/confidence.
- `MetadataRecord`: identity, field provenance, provider ID, fetch time, refresh
  generation, match status, descriptions/artwork/genres/date/credits and scores.
- `Rating`: source label/ID, original value and scale, nullable vote count,
  normalized display value, score kind, retrieval time. Unknown stays unknown.
  A game's effective overall rating references one eligible sourced overall score
  and is shared by its overlay, details and dynamic Top query.
- `TransferRecord`: source version/checksum, exact artifact and destination,
  stage path, durable offset, lifecycle state and error; never persisted tokens.
- `InstalledArtifact`: exact owned paths, game/edition members, verified hashes,
  source reference and installation state. Library presence is not ownership.

Proposed names may change during implementation; these distinctions may not.

## 3. Shared requirements

### CORE-01 — Separate files, metadata, and device residency

Browsing and scraping must work for remote games without downloading ROM bodies.
Metadata failures must not block browsing or downloading already identified files.
Removing a local install must leave the remote library entry, metadata, favorites,
and remote source intact. No bulk mirroring is introduced. Automatic local ROM
eviction is confined to the explicitly configured CACHE-01 policy; browsing,
scraping and filtering do not themselves authorize it.

Acceptance: a remote-only game can be scraped and browsed with zero ROM payload
requests; it remains visible after removal of its local installation.

### CORE-02 — Exact identities and platform mappings

Persist provider IDs, not just cleaned filenames. Map folder aliases to canonical
R-Shop systems using explicit, testable mappings and user-correctable assignments.
Duplicate filenames across folders/accounts must remain distinguishable. Group
region/revision/disc variants without merging distinct games, hacks, or patches.
Unknown platforms and ambiguous matches must be visible, not silently guessed.

Acceptance: fixtures cover Nintendo/Sony/Sega/Microsoft folder aliases, duplicate
names, two regions, two discs, a translation and a same-base hack. Only systems
actually supported by the app become active; unsupported mappings are reported.

S7 catalogue eligibility detail (2026-10-08): a normally mapped console's
descendant `Patches` folder declares patch resources, not playable game entries.
The live collection exposed 32-byte palette `.bin` files in patch source trees
being counted and scraped as Mega Drive games. Exclude that resource subtree
from the console's game projection using actual published folder IDs/ancestry,
not display-path splitting, numeric-title rejection or a global `.bin` ban.
Keep the complete published Drive snapshot and all cloud/local files unchanged.
The explicitly selected mapping folder is the boundary: selecting a folder
inside such a subtree deliberately establishes a new scope; an ancestor outside
that mapping must not silently exclude it. Ordinary Hacks/T-Eng folders and
genuine numeric ROM filenames remain eligible. A folder with a slash in its
Drive name is not two folders. Saved metadata jobs retain their captured members,
requests and outcomes; later normal cache reconciliation does not rewrite them.
Verify real SQLite provider traversal, nested/paged resource trees, explicit
mapping boundaries and normal native refresh without ROM-body requests/deletion.

### CORE-03 — Compatible migrations

Migrate current config, SQLite metadata, queue, favorites and installed references
without dropping existing sources or user selections. A legacy anonymous rating
may be retained as legacy/stale data but cannot count as a fresh verified score.
Removing a provider or revoking access must not delete local games or saves.

Acceptance: migration/restart fixtures preserve upstream records; old ratings do
not satisfy a fresh scrape or acquire invented provenance.

## 4. Feature A: Google Drive

### DRIVE-01 — Native, read-only account authorization

S7 token-lifecycle detail: retain a successful account-bound read-only grant only
in process memory. Background Drive operations must not repeat native scope
authorization while that grant remains usable. Check the connected account before
reuse; retire the grant on explicit interactive connection or sign-out, and renew
on a real API token rejection. Concurrent rejection of an older token must not
retire a newer successful grant. Do not persist credentials, add timer-based token
leases, bypass consent or silently select another account.

Cold process restart and signer-preserving app updates must restore authorization
for the previously explicitly selected Android account without opening account
selection. Persist only its private account ID/email reference, scoped to the
OAuth client, not authentication/authorization tokens. Use account-bound native
authorization with prompting disabled; a missing reference, revoked consent or
account mismatch requires explicit connection. Explicit sign-out/revocation clears
the reference so restart cannot resurrect the disconnected selection. This
clarifies DRIVE-01 session continuity, not permission to persist bearer tokens.

Authorization-service/network unavailability is not evidence of missing consent.
Preserve the saved account reference and report a retryable service failure,
not "Reconnect in Sources". Only an actual interaction/setup/account-selection
requirement enters the authorization-needed queue state. Do not hide outages
by clearing credentials, initiating consent automatically or adding timed retries.

Use native Android Google authorization behind a Flutter adapter and Drive API
v3. Support account selection, sign-out/revocation, token renewal and an explicit
reauthorization state. Do not persist bearer tokens in catalogues, exported config
or queue records. Do not borrow another application's OAuth client or secrets.

For an existing personal library use `drive.readonly`. Explain that this grants
account-wide read access: the selected library folder is an app-enforced boundary,
not a folder-scoped OAuth permission. `drive.file` must not be represented as
automatically granting every existing descendant of a selected folder.

Acceptance: consent/decline, renewal, revoked access and offline two-account
isolation tests; native live authorization evidence before feature completion.
On 2026-10-04 the user explicitly waived the live second-account isolation check:
do not require adding another account to a device or the Google project, and do
not let that check block delivery. Offline isolation contracts remain required.
This waiver is not live isolation evidence. ROM catalogue/download operations
invoke no Drive mutation methods. SAVE-01 separately defines the only authorized
backup-write boundary; it does not expand the ROM source's permissions.

### DRIVE-02 — Folder selection and paginated catalogue

Provide a native-app folder-selection flow and explicit per-console mappings.
Opening the mapping editor preserves existing assignments and empty selections.
Unique observed folder aliases are passive suggestions, not selected mappings;
saving one explicitly chosen console must not enable other suggested consoles.
Verify unchanged save, explicit addition, clear/cancel and preservation of other
sources' mappings through the normal configuration write path.
Enumerate the selected personal My Drive subtree using IDs and pagination; allow
nested folders. Do not traverse the whole account or read file bodies for indexing.
Persist a refresh checkpoint and publish a new catalogue snapshot only after a
successful traversal. An interrupted/error refresh must not look like an empty
library or remove existing entries. Reflect renamed/moved/deleted entries on a
successful refresh without changing existing installed files.

S7 traversal implementation detail (2026-10-06): next-folder scheduling retains
durable insertion order, exact scope/generation and the saved page cursor. Use
the pending-work index and a work-first lookup rather than scanning/sorting the
whole catalogue for each folder. Existing databases receive the additive index
without resetting active/pending generations or changing entries/checkpoints.
Publication and final folder-boundary validation remain unchanged.

S7 publication transport detail (2026-10-07): recheck every observed folder in
bounded Drive v3 metadata batches of at most 100 exact IDs. Use the documented
fixed-origin batch endpoint with read-only inner GETs, bounded response bytes,
exact response-ID reconciliation and the existing account/cancellation rules.
Every folder's identity, name, parent and supported-folder status must still
match; missing, changed, malformed or failed replies prevent publication. Keep
the current generation/cursors and old published snapshot on interruption.
Batching reduces HTTP round trips, not quota usage, and supplies no subtree
snapshot transaction or file recovery/removal authority.

S7 published-catalogue query detail (2026-10-07): root pages use the indexed
scope/generation of the validated traversal snapshot, excluding its root record,
without rebuilding the descendant tree for every page. Subfolder pages still
traverse only that folder's descendants, using an indexed parent lookup for each
visited folder and an exact file lookup for returned records. Preserve published
generation checks, supported-root validation, ordering and page boundaries. This
also applies to the existing source exclusion report and folder-mapping reads;
it does not infer membership across sources or unpublished generations.

Expand only actual folder rows in that recursive walk. Select the bounded,
ordered child-entry page from those folders, including nested folders and binary
files in the same existing order. ROM leaves cannot have children and must not
inflate recursive expansion work. Verify the actual production CTE's expansion
count on a dense multi-folder fixture, alongside returned pages and query plans;
this optimization must not change membership or introduce a latency timeout.

First scope: ordinary binary files in a selected personal My Drive subtree.
Shared Drives, Workspace document export and shortcut traversal are not supported
initially; surface them explicitly instead of following them outside the root.

Acceptance: multi-page/nested fixtures, duplicate names, rename/move, deleted file,
lost access and interrupted refresh; no root escape or false deletion on failure.

### DRIVE-03 — Normal queue integration

Drive must appear alongside existing sources in setup, source badges, connection
health, catalogue refresh and the existing persistent download queue. Retain queue
ordering/concurrency controls. Token resolution occurs at request time and on
authorized renewal, not by saving an authenticated download URL. Avoid alternate
provider fallback unless exact artifact identity is established.

Acceptance: enqueue/reorder/restart/cancel with mixed existing and Drive sources;
no provider choice or special console menu is needed to use Drive files.

### DRIVE-04 — Verified, resumable streaming

Use binary media downloads and bounded streaming buffers (at most 4 MiB of
application transfer buffers per active stream; no whole-ROM buffering).
Persist resumable bytes only on the Android device in app-owned staging excluded
from emulator/library scans. Prefer staging on the destination volume; measure
actual peak space when a cross-volume copy is unavoidable. Never create partial
files in Google Drive or the host archive.

Append only when artifact identity/version still matches and the HTTP range
response starts at the durable offset with a consistent total. A changed source,
wrong range, ignored range, truncation or checksum mismatch must not produce an
installed game. A full-response restart must explicitly discard the old partial
for that transfer, never concatenate it. Check available size and provider checksum
before publication; absent trusted checksum is a visible verification blocker,
not silently equivalent to verified. Compare source metadata again to detect
mid-transfer changes. Compute hashes by streaming.

Acceptance: valid resume, HTTP 200/206/416, wrong range, truncated response,
changed source, missing/mismatched checksum and restart/crash fixtures; a large
file test demonstrates bounded buffers independent of ROM size.

### DRIVE-05 — Durable lifecycle and truthful completion

Represent queued, transferring, paused, awaiting authorization, verifying,
publishing, completed and failed states explicitly. Cancellation waits for
resource shutdown and durable checkpointing; late callbacks cannot publish after
cancellation. Reconcile an interrupted publication from durable state, rather
than declaring success from filename existence alone. Keep an old valid target
until its replacement is verified and safely published. Use atomic rename only
where the filesystem actually supports it; otherwise implement a journaled
publication protocol and verify recovery on the target storage API.

Acceptance: cancellation at transfer/verify/publish boundaries, process death,
relaunch, existing-target collision and cross-volume recovery tests. Completion
appears only after installed-state commit; cancellation does not rely on sleeps.

### DRIVE-06 — Usable, save-safe local installations

S7 mixed-catalogue integration detail (2026-10-07): download availability belongs
to the exact selected entry, not its console's configured providers. A missing
local cache row without a source is unavailable; never borrow a namesake's
provider or Drive identity. Keep installed local management available. In mixed
variant pickers, touch/controller selection must queue only variants with their
own source; unavailable variants stay visible and explicitly labelled. Drive
entries also require the exact artifact and must respect a declared denial of
download capability. A missing source must not create a failed queue item.

Install already emulator-ready files supported by the mapped system (including
CHD/RVZ/WUA where supported). Do not add Android media conversion. Preserve
multi-disc/bundle dependencies and playlists using safe relative paths; no bundle
is marked ready while a required member is missing. Unsafe or unsupported archive
layouts are reported, not installed optimistically.

Manual local removal is explicit; automatic removal requires a configured
CACHE-01 policy. Both are limited to installation-manifest-owned ROM paths.
Revalidate file identity against the installed manifest immediately before removal;
ownership recorded in the past is insufficient if another app replaced the file.
Preserve changed or ambiguous files and report a conflict. Reject path escapes and
links that would redirect a removal outside the recorded installation boundary.
Do not recursively delete a guessed game folder or delete saves, emulator
configuration, BIOS, unrelated files, or cloud originals. Existing unmanaged
files require deliberate adoption with identity checks before managed removal.
Show the planned files and space reclaimed. Do not apply LoLSuite device-sync
retirement rules to R-Shop installations; document how to avoid an external sync
refilling an intentionally removed on-demand game.

S7 adoption detail (2026-10-06): the existing exact-byte review may explicitly
adopt one supported, standalone emulator-ready file after a new current
local/cloud comparison. A saved observation alone cannot adopt it. Close native
reads, recheck the public identity, then atomically record the exact installation
and target owner with explicit adoption provenance; do not pretend a download,
stage creation or rename occurred. Conflicting owners, changed bytes, cancellation
before commit and failed commits preserve the unmanaged file without an ownership
claim. Bundles and archive extraction remain outside this single-file route.
S7 archive recovery detail (2026-10-06): a Game Gear ZIP may be treated as one
emulator-ready file only through the explicit Game Gear mapping and a validated
single safe `.gg` member. Preserve the exact cloud archive bytes and filename;
do not extract or rename it to a guessed ROM extension. Validate its bounded
ZIP structure, matching local/central headers, member size and CRC before
publication/adoption, on recovered publication and before emulator handoff.
Reject encrypted, multi-member, unsafe-path, ZIP64 and malformed layouts.
Persist the explicit archive platform in the immutable transfer intent; old
untyped archive intents cannot silently acquire format approval. Prove the
normal queue -> verified installation -> existing RetroArch core -> offline
use -> exact removal/re-download workflow before this format permits migration.
The RetroArch route uses a document-shaped read-only grant for the single owned
ZIP leaf, retaining its filename through RetroArch's SAF VFS. It grants neither
directory/prefix/persistable access nor writes; root, sibling and nested document
requests are rejected. The existing installation and pinned-object checks remain
mandatory at every open. Other emulator URI routes remain unchanged.
Adoption does not delete anything or waive MIGRATE-01's ranking, format-restore,
save/sync and execution-time revalidation gates. Reuse the existing verified owned
installation/removal path rather than introducing an alternate deletion engine.

S7 observed Sega ZIP recovery detail (2026-10-08): the existing SD inventory also
contains Mega Drive, Master System and SG-1000 single-cartridge ZIPs. Current
read-only directory checks and one native listing per console confirm `.md`,
`.sms` and `.sg` members respectively. Extend the existing bounded ZIP validator,
exact transfer/publication, separate read-only observation and RetroArch grant
route for these explicit platform/member pairs, retaining its single-member,
path/CRC/size/layout checks and work budgets. Reuse the installed Genesis Plus GX
core without changing its settings, installing a core or treating 32X as supported
by that core. A ZIP suffix alone never supplies the console mapping. Raw-member
identifiers may serve fresh metadata matching only after the complete local
container matches the current Drive artifact; they never prove cloud-container
equivalence or grant ownership. Verify normal online/offline/identical-restore
workflows on the Thor before claiming these format gates satisfied. Bundles,
unknown members, current cloud readability, retention and removal gates remain
unchanged. This is required MIGRATE-01 format integration within S7, not S8 work.

S7 N64 archive recovery detail (2026-10-06): explicitly mapped standalone N64
7z/ZIP files may retain their exact archive bytes and filename when validation
finds exactly one safe `.z64`, `.n64` or `.v64` member with matching N64 byte-order
signature. Reuse the owned installation and exact document-leaf RetroArch grant,
using the installed Mupen64Plus-Next core. Do not extract, convert or mutate ROMs.
For 7z, admit only single-stream COPY/LZMA/LZMA2 layouts, plain or encoded headers,
with bounded metadata, dictionary and decompression work and verified CRCs. Reject
encryption, multiple members/streams, unsafe paths, unsupported filters, malformed
ranges and trailing data before installation. Valid single-LZMA RomVault archives may contain the
documented 32-byte `RomVault7Z01`/`RomVault7Z02` structured metadata block immediately
before the encoded next header. Admit it only when its CRC, absolute header
position and header size exactly agree with the validated signature/next header;
do not ignore arbitrary gaps or add trailing-data tolerance. This preserves the
requested source archive bytes, rather than repacking an otherwise valid archive.
ZIP keeps the existing strict
single-member layout rules. Persist `n64` as immutable archive mapping, never infer
approval for legacy untyped archives. Host validation is not live recovery proof:
the normal queue/offline boot/removal/re-download gate remains required before
this format can permit migration.

S7 Game Boy recovery detail (2026-10-07): extend the existing owned archive route
to explicitly mapped standalone `gb` 7z files, with one safe `.gb` member within
the existing 16 MiB streamed validation budget. Preserve the exact archive bytes
and name; do not extract, repack or infer approval for ZIP, GBC, GBA, bundles or
legacy untyped transfers. Validate the pinned object before publication, recovery
and each handoff using the existing complete stream/CRC and namespace checks.
Persist `gb` in the immutable transfer intent. Use the exact read-only document
leaf grant and installed RetroArch SameBoy core; no directory/prefix/write or
persistable grant. Prove normal queue download, actual online and fresh offline
boot, exact owned test removal and identical re-download in an isolated target.
Preserve original ROMs, saves, BIOS and emulator settings. Metadata identification
alone does not satisfy this independent restoration requirement or authorize SD
removal; every MIGRATE-01 ranking/current-byte/review gate remains applicable.

S7 SNES archive recovery detail (2026-10-07): explicitly mapped standalone SNES
7z files use the same bounded single-member decoder and exact owned document
leaf. Require one safe `.sfc` or `.smc` member, complete stream/CRC checks and the
existing 16 MiB raw budget. Preserve all raw bytes, including any copier header;
do not normalize, repack or invent a universal SNES magic/header test. Container
validation establishes bounded readable bytes, not game identity or bootability.
Bind streamed raw digests to the current cloud container for normal metadata
identification. Persist `snes` in the immutable transfer intent, require the exact
console mapping, and revalidate before publication, adoption and offline open.
Use RetroArch's Snes9x core through the existing read-only owned leaf route.
Prove normal download, actual online/cold-offline boot, exact owned removal and
identical re-download in an isolated destination before migration approval.
ZIP, multi-member MSU/PCM bundles and untyped transfers are not approved by this
single-ROM path. Preserve original ROMs, saves, BIOS, settings and unresolved
bundles; all MIGRATE-01 ranking/current-byte/review gates still apply.

Acceptance: download -> verify -> open in existing emulator -> offline use ->
explicit local removal -> re-download; multi-disc, replaced-owned-file,
redirected-path and save-preservation fixtures,
plus an actual target-device proof using a user-authorized test artifact.

## 5. Feature B: independent metadata and cover ratings

### META-01 — Fresh scoped scraping, not a historical import

Provide fresh full-library, per-system, per-game and failed/unmatched retry jobs.
A selected job operates on a stable catalogue generation and fetches current
provider data for its selected identities, including games not installed locally.
Full-library jobs are supported but need not be run to exhaustion for delivery.
Old `gamelist.xml` scores/descriptions must not seed the new trusted baseline or
let items be skipped. Existing old files remain untouched; no destructive purge
is needed to create a new metadata generation.

Acceptance: seed a legacy cache, run a bounded fresh job, and prove every eligible
identity in that selected scope was requested or has an explicit
unresolved/setup/error outcome. Report requested,
matched, ambiguous, unmatched, failed and rated counts separately. Finished
traversal does not mean all games have metadata or reliable ratings.

### META-02 — Real standalone provider access

Implement ScreenScraper as the initial independent metadata provider, retaining
the existing RomM integration as an optional adapter. RomM is not a dependency.
Supply descriptions, genres, release information, developer/publisher, artwork,
screenshots and ratings where returned. Model provider capabilities and platform
IDs explicitly; missing data must remain missing. No hardcoded score dataset,
HTML challenge bypass, or scraping of a user's historical browser state.

Use the user's supplied standard ScreenScraper credentials; a developer account
is not a user prerequisite. Provider application authentication, if enforced by
the API, remains a distinct integration responsibility: verify the standard-account
route and resolve legitimate application access without extracting/reusing
RetroBat's credentials or claiming a rejected request succeeded. A provider-side
rejection must identify the exact failing boundary, not imply the user's standard
account password is wrong. Keep user credentials in secure storage and any
application configuration out of version control. Redact query-string credentials
from all HTTP logs and errors. Do not claim secrets embedded in a distributed
APK are confidential; distribution policy must be resolved before release.

Acceptance: authenticated live lookup with the fork's legitimate API access;
offline fixture contract tests, bad credentials and unsupported-platform behavior.

S7 platform detail (2026-10-08): the authenticated `systemesListe.php` response
explicitly lists Nintendo DSi/NDSi/DSi as common names for provider platform 15.
Map R-Shop `dsi` requests to that verified provider ID while retaining distinct
DSi game/edition/platform identities, source mappings and saved requests. Do not
infer a DSi-to-NDS collection merge, official classification, reliable score,
archive restoration or SD removal eligibility from the provider alias. All
existing wrong-platform, edition, ambiguity and migration checks still apply.

### META-03 — Evidence-based matching

Prefer verified provider IDs or compatible known ROM identifiers; otherwise use
platform/title/release evidence and preserve candidate confidence. Container
checksums (CHD/ZIP/etc.) must not be treated as raw-ROM hashes. Do not download or
decompress every remote ROM to compute identifiers. Ambiguous matches require
review and must not silently publish a score. Persist manual corrections without
losing them on refresh. A conversion or rename must not duplicate the game.
Cached review must show the original artifact filename/folder and disc/patch
labels alongside the cleaned search title, so edition classification can be
checked without guessing or requesting ROM bytes.

Catalogue lookup detail (S7, 2026-10-06): when release facts are absent, a single
standalone artifact's explicit, unambiguous filename region tag may narrow the
provider request. Legacy entries use their original cached filename, not their
cleaned title. Never parse a folder path as a filename or choose one of several
regions; bundles remain unresolved by this hint. Existing release facts and
explicitly cleared manual regions take precedence. The hint is not an assigned
region, content classification, verified match, score or removal authority. Saved
jobs keep their captured requests; new capture does not rewrite running work.

NDS catalogue-title detail (S7, 2026-10-07): the observed four-digit retail and
`z` plus three-digit catalogue numbers before ` - ` are listing ordinals, not
game-title words. Omit that narrowly shaped leading prefix in NDS provider search
and exact candidate-title comparison. Preserve the original captured title,
raw-ROM filename, game/edition identity and request JSON; record the derived
search title/method when a qualified match is published. Do not alter other
platforms or actual game numbers lacking this prefix shape. This is title
discovery only: unknown/modified editions remain reviewable, and existing
classification, regional evidence, ambiguity, score and migration gates apply.

Acceptance: ordinary releases, punctuation/localization variants, wrong-platform
matches, container hashes, conversion/rename and conflicting candidates; false
matches are rejected and correction survives re-scraping.

S7 identification detail (2026-10-06): a supported DVD CHD v5 header can supply
its declared original ISO SHA-1 and logical size, never the container or combined
metadata checksum. Treat this as lookup evidence, not validation of the CHD body.
Unsupported/CD/parent-dependent layouts remain unresolved. The shared provider
must retain the actual requested ISO size. Live API v2 responses for two large
PS2 DVDs returned an exact original SHA-1 but capped `romsize` at 2,147,483,647;
this is observed wire behavior, not a documented provider guarantee. Only a
raw-ISO request larger than that boundary with an exact nonzero SHA-1 and every
other supplied hash agreeing can record `rawRomSha1AndCappedSize`. It must not
claim exact size verification. Other size/hash/platform conflicts still fail;
classification, patch ownership, reception, transfer and migration gates remain
unchanged. This does not authorize downloading every remote ROM or replacing
strict cloud/local integrity checks with a CHD header declaration.

Normal collection identification detail (2026-10-06): for a mapped, explicitly
supported uncompressed standalone ROM/ISO, the versioned Drive file's MD5/SHA-1
can describe that ROM directly. Do not promote checksums of ZIP/CHD/RVZ or other
containers, ambiguous multi-member editions, unsupported formats or stale manual
raw assertions. An exact cryptographic raw match may establish an otherwise
unclassified official release only when ScreenScraper explicitly returns
`notgame=false` and all five `hack/trad/demo/unl/beta` flags as zero. Missing
flags, CRC-only evidence, manual unknown/corrections, patch/base relationships
and declared modifications stay reviewable. Persist the provider facts and
current identity/metadata/item binding together, including durable shared-store
recovery. Rename-only changes preserve those facts; replacement bytes retire
automatic classification and assigned release facts, without deleting manual
evidence. This supplies metadata identity, not reliable reception or Top rank.

S7 standardized identification policy (2026-10-06, explicitly authorized by
the user: "Yes—standardize matching"): replace the former requirement for
identical developer/publisher wording and full regional dates with deterministic
evidence tiers. Exact raw cryptographic evidence and explicit identity corrections
retain their existing priority. Otherwise, an already classified unmodified
official edition may match a uniquely agreeing, bounded provider result using a
nonempty exact normalized title, mapped platform and explicit compatible region.
ScreenScraper title discovery requires an exact regional (or worldwide) title and
regional release evidence; it must not claim raw-byte verification. IGDB requires
current bound ScreenScraper release facts and a matching regional release year.
Day/month disagreement or different/missing company wording alone is not a veto.
Known year, region, platform, edition and modification conflicts still reject;
missing required evidence, truncated results and multiple qualifying candidates
remain reviewable. Official ports, remakes, remasters and bundles may match their
own provider records, never a parent's score. No fuzzy title, invented confidence
weight, highest-score selection or title-only classification of unknown editions.
Keep hacks, translations, audio/restoration editions, revisions and base-linked
editions separate. Persist the matching method and captured source facts, including
the source fingerprint; revalidate current binding before atomic publication and
retain provenance through shared-store recovery. Saved requests remain immutable.
Reception, vote-count, ownership, freshness, canonical grouping and exact
recoverable cloud-byte requirements for SD deletion are unchanged.

S7 local archive identification detail (2026-10-06): the existing bounded N64
7z/ZIP and Game Gear ZIP validators may supply streamed raw member identifiers
from an already present exact leaf under the configured console target. Verify
the complete container size and all supplied cryptographic Drive checksums,
revalidate the current rooted Drive artifact before/after reading, and reject
local namespace/content changes. No extraction, remote ROM-body request, target
creation, installation/adoption or removal is authorized by a metadata read.
Persist raw-member evidence bound to that exact versioned artifact atomically
with the job request; changed bytes retire it, while manual/modified/ambiguous
editions remain protected. This identifies bytes, not reception or migration
authority, and does not turn container digests into raw-ROM digests.

S7 nested local identification detail (2026-10-09): root-level archive copies
retain priority. If that exact leaf is absent, the same metadata-only reader may
check one exact nested parent beneath the configured console target, derived from
the artifact's validated cached ancestor IDs/names up to the selected Drive
folder ID. Never derive local paths from display paths, search other SD folders,
follow links or accept unsafe path components. Inaccessible, changed, unsupported
or checksum-mismatched root files do not permit an alternate lookup. Retain all
complete-container, raw-member, current-cloud and atomic job-binding checks;
journal the actual inspected parent/leaf without granting installation ownership
or removal authority. Existing saved job membership/completed outcomes stay intact.

S7 Game Boy archive identification detail (2026-10-07): extend that same
read-only, exact-local-leaf workflow to explicitly mapped Game Boy/Game Boy Color
7z artifacts already present on the SD card. Reuse the bounded single-member
7z decoder with a 16 MiB raw-member budget (plus the existing bounded header
overhead for the complete file), unchanged header/dictionary
limits and complete CRC/stream validation. A Game Boy member must have .gb;
Game Boy Color permits .gb/.gbc. Reject other platforms, unsafe names, extra
members, unsupported layouts/codecs and changed local/cloud bindings. Keep raw
member digests separate from the complete container's Drive digests. Extension
validation itself establishes neither official classification nor console
identity; the normal exact provider-match/explicit-flags rules still apply.
This identifies existing bytes for META-01/META-03. It does not add archive
installation/emulator/removal support or authorize remote ROM-body downloads,
extraction, ownership inference, ranking/removal exceptions or rewriting saved
job membership/completed requests. Verify the normal persisted worker and real
already-local multi-entry provider workflow before claiming native integration.

S7 GBA archive identification detail (2026-10-07): the current GBA census contains
hundreds of exact local/cloud container matches. Extend the proven metadata-only
7z route to explicitly mapped GBA archives with one safe `.gba` member and a
32 MiB raw work budget. Reuse complete stream/CRC validation and the existing
header/dictionary bounds, container checksums, local/rooted-cloud revalidation,
atomic version-bound evidence and explicit modification/manual-state protection.
The suffix does not establish provider identity or official classification.
Unsupported ZIP/other layouts remain unresolved. No extraction, remote ROM body,
installation/adoption/removal support, completed-request rewrite or new scoring
exception follows. Verify the native decoder, ordinary persisted provider/shared
recovery path and real multi-entry already-local workflow. NES/SNES profile
expansion is not implemented merely because the same decoder could support it.

S7 NES archive detail (2026-10-07): the completed NES census has 1,498 exact
local/cloud archive-byte matches, but the existing owned archive route cannot
identify or restore this actual collection. Complete that required migration
boundary with an explicit NES 7z profile: one safe `.nes` member, a 16 MiB raw
budget, a valid iNES/NES 2.0 signature and unchanged bounded header/dictionary,
complete stream/CRC and pinned-file checks. Existing local metadata identification
retains exact container/cloud checks and version-bound publication, with no
remote ROM-body request or saved-request/membership rewrite. Installation,
adoption and offline reopen retain immutable NES mapping and the exact owned
read-only leaf grant. Use the installed RetroArch FCEUmm core after verifying its
actual availability. Prove the normal download/online and cold offline boot,
owned removal and identical re-download cycle in an isolated target. Wrong
members, mixed mappings, unsupported layouts and unproved bundles stay rejected;
no SNES expansion, inferred official classification or ranking exception follows.
Preserve original ROMs, saves, BIOS and emulator settings. This is an ordinary
format integration for META-01/META-03 and MIGRATE-01 in the sole ACTIVE S7.

### META-04 — Hacks, translations and score ownership

Support distinct content tags for `Hack`, `T-Eng`, `Dub`, `Undub`, `Uncensor`,
homebrew, demo and unmodified official releases, with unknown/provenance where
uncertain; tags may overlap. Preserve general translation status and translated
language separately: `T-Eng` means an English translation, not merely an official
English-language release. `Dub` and `Undub` describe audio modifications;
`Uncensor` describes restored/uncensored content, not an age-rating category.
Normalize known tag aliases but do not infer patch features from a base game's
language or title alone. A release may, for example, be `T-Eng + Undub + Uncensor`.
Keep the base-game relationship separate from the modified release's identity.
Use a hack-specific score only when that project is matched. A translation can
show an original-game score only explicitly labelled as such, never as a rating
of translation quality. If only an uncertain base match exists, omit the overlay.

Acceptance: a highly rated base title cannot give an unrelated hack its rating;
two patches and translated/unmodified editions remain distinguishable; unrated
hacks remain browsable and are not declared poor quality. Fixtures distinguish
official English from `T-Eng`, `Dub` from `Undub`, and independent `Uncensor` status,
including a release with several tags and a genuinely unknown tag classification.

### META-05 — Sourced ratings, not invented popularity

Store original scale, provenance and nullable vote count. Normalize valid scores
to a common display scale without changing their meaning: ScreenScraper documents
a score out of 20, so 17/20 can display as 85/100. Validate endpoints, missing and
out-of-range values; do not convert missing values to zero. Preserve the raw value
for inspection. Do not call a community/unknown aggregate a critic score or a
popularity statistic. Do not attach other providers' logos to it, fabricate vote
counts, select the highest provider score, or invent a cross-provider weighted
formula. Prefer an externally defined overall/consensus score whose meaning and
sample support can be established. A score may be displayable without yet being
an acceptable basis for claiming a consensus-aligned Top.

Acceptance: scale/provenance/null fixtures and representative live records.
Users can see source, original score, retrieval date and vote count when known;
unknown count is explicit. Scraping freshness is not proof of rating reliability.
Before enabling Top claims, evaluate the ranking basis against independent
critical/community reception for a recorded representative sample of at least
20 matched games across four consoles, including high, middle and low reception,
older titles and modified releases where independent evidence exists. Record
source coverage, sample support, edition mismatches and material disagreements;
resolve unexplained disagreements instead of hardcoding individual title boosts.
Include a low-vote extreme-score fixture that cannot masquerade as well-supported
consensus. Missing sample information requires an explicit confidence assessment,
not an invented vote count or blanket reliability claim.

ScreenScraper is the first candidate score source, not a pre-approved reliable
ranking oracle. If it cannot support this gate, integrate an appropriate legitimate
aggregate-score source (such as IGDB, with its documented critic/community counts)
through the same metadata interface. Resolve that dependency in S4 before S5 Top
acceptance. This is required remediation when needed, not an optional deferral.
Any additional API access remains subject to authorization/credential rules.

### META-06 — Persistent bounded scrape jobs and cache

S7 pause detail (2026-10-07): when a Drive header/local-archive identifier read
reports typed cancellation for the owning job's cancellation signal, join the
read and finish with the existing durable Paused outcome, not an operation
failure. Keep the current item pending without publishing raw evidence or
starting its provider lookup; Resume retains the saved job and completed items.
Cancellation without that signal and other errors racing with Pause remain
errors. This normalizes the existing cancellation contract, not provider retry,
job membership or matching policy.

Store per-item progress and refresh generation; cancellation/relaunch resumes the
same job without repeating its completed items. Explicit full re-scrape starts a
new generation. Coalesce duplicate game lookups. Respect provider-reported quota,
concurrency and throttling instructions; default to one metadata request worker.
Show quota/auth/offline failures with actionable resume states, not busy loops.
Keep metadata and artwork caches separate from ROM residency. An unsuccessful
refresh cannot wipe usable cached data; old/stale scores must be labelled.

Saved-job recovery detail (2026-10-06): normal collection settings must allow
selection of an older saved metadata job for the selected provider, with bounded
keyset-paged local reads. A newer console pass must not make an older paused pass
unreachable. Selection loads the existing report and linked artwork only; it
does not create a generation, perform lookup requests or infer a new scope from
the Fresh re-scrape console selector. Resume uses the selected persisted ID and
does not repeat completed items. Reject jobs belonging to another provider and
standalone artwork IDs; keep existing selected-game refresh scope unchanged.

Acceptance: quota exhaustion, offline mode, duplicate demand, pause/restart and
provider outage fixtures. No per-card network requests occur while scrolling;
metadata storage, work queue and buffers stay bounded for a 30,000-game fixture.

### META-07 — Shared metadata-backed query and ranking semantics

Implement the query/filter contract with metadata persistence, before wiring the
UI. Library and per-system views must use the same semantics for content tags,
genres and rating order, while preserving existing region/language, installed,
favorite, search and shelf constraints. Index/query cached fields; filtering must
not trigger scraping or ROM downloads. Use a bounded paged result rather than
loading full metadata/artwork records for the entire library on each keystroke.

Establish collection membership and the explicit console/collection scope first,
select eligible game/project groups, then order by the accepted effective overall
score shown on the covers and assign stable ranks. Apply the Top-N membership
predicate before content tags, genre, search, installed, favorite and shelf-view
filters. Those filters intersect the existing ranked membership; they never
promote a lower-ranked game or refill the list. These are dynamic database results,
never persisted fixed lists or copies of the provider's global Top games. Recompute when a
successful collection refresh, score refresh or explicit ranking-scope change
affects the ranking; other filter changes only recompute the intersection.
Preserve focus by game identity when visible membership/order changes. Use
stable identity-based tie breaking. Rank one canonical game/project once, not
once per region, revision or disc; matching editions remain selectable. Respect
edition-specific score ownership and never choose a base score for a hack just
to qualify it for a Top result.

The initial candidate overall score is ScreenScraper's normalized game score,
subject to META-05's reception-validation gate. For existing RomM-backed games,
use an identified, current overall score only when the primary score is absent
and the basis is comparable/accepted under that gate; document deterministic
source precedence and retain attribution on the card/details. Anonymous legacy
averages are not fresh evidence. There is no required provider-choice step and no
new weighted-average formula: select a credible sourced overall score, do not
manufacture one. The same effective overall score selection must be used for
display and ranking. Unknown/stale/untrusted scores remain available in ordinary
browsing but do not receive an invented ranked position.
Show actual ranking coverage and label rankings provisional when missing or
unresolved scores prevent a defensible whole-collection claim. Do not pretend
25 scored results prove all unscored games rank below them. Show fewer than N
results when only fewer eligible games or intersecting filter matches exist.
Unknown vote count stays visible; it does not imply a large voting sample.

Provide 'Match any' and 'Match all' for selected content tags, with 'Match any' as
the default, and AND with other filter dimensions. 'Match all' supports browsing
`T-Eng + Undub + Uncensor` specifically. Thus 'T-Eng + Top 25' means the T-Eng
members of the collection scope's Top 25, possibly zero or fewer than 25 results;
it is neither the best 25 translations nor Top 25 plus uncapped translations.
Translation/hack tags can overlap; unmodified official releases are a distinct
filter value. Unknown classifications have their own visible option.

Acceptance: matching library/per-system query results, rank-before-tag-filter,
multi-disc/region deduplication, overlapping tags, no unrequested extras,
stable ties, collection-only membership, score/add/remove-driven recomputation,
any/all tag matching, sparse/unrated coverage, restart persistence and indexed-query
resource tests on the large fixture. No network requests while filtering.

### META-08 — Durable shared metadata and ES-DE publication

Persist credential-free scraped records and validated artwork outside the
uninstall-scoped app directory, in an explicitly selected shared location.
Keep exact source/account/artifact and edition/provider bindings, provenance,
retrieval dates and schema/generation information with that data. Keep secrets,
tokens and operational installation/transfer state private. The internal metadata
and query projections must be rebuildable from the durable records without
repeating completed provider lookups or artwork downloads. Reconnecting access
and reselecting a shared directory after reinstall are not loss of scraped data;
do not claim recovery of settings or installations not included in this store.
Handle revoked storage permission, unavailable/remounted storage and interrupted
publication explicitly without replacing the last usable generation. App-private
metadata already present must migrate without dropping verified facts or files.

Settings and library readers join the same catalogue-aware recovery operation.
Reopening settings or switching metadata providers must not independently repeat
a full unchanged-catalogue rebuild. A real catalogue notification, including one
arriving during an earlier recovery, must still schedule recovery of that newer
snapshot; do not coalesce different catalogue states at the raw-store boundary.

Artwork recovery detail (2026-10-07): rebuild the immutable artwork receipt
projection in bounded transactions without opening every image body during
metadata/settings startup. A receipt is not proof that a file is currently
available. Every image consumption must validate its bounded current length and
content-addressed SHA-256 before returning a cover/screenshot path. Missing,
same-size replaced or oversized bodies produce the normal fallback without a
network request or erasing usable text/score metadata. Keep full validation at
publication, migration and ES-DE export boundaries.

Use the published remote catalogue, not local ROM presence, as the membership
input for scraping and shared metadata updates. A successful catalogue/provider
refresh updates exact affected identities and their current metadata; an outage
or incomplete refresh cannot publish an empty collection or erase usable data.
The ROM catalogue remains read-only: changes come from Drive metadata, rich facts
from the legitimate metadata providers. No ROM body requests are needed.

Reuse existing ES-DE covers/screenshots only after validating their console,
edition and expected relative ROM-path association. ES-DE filename conventions
are not sufficient evidence to merge two games, regions, revisions or patches.
Never treat an old gamelist score or description as a fresh provider response.
Keep R-Shop's richer identity/provenance records alongside, rather than using
gamelist.xml as the authoritative provider cache.

Publish supported current fields into the selected ES-DE gamelist/media layout
for explicitly mapped remote editions, including ROMs absent from local storage.
Resolve their expected local paths from the established installation mapping,
never guessed filenames or cloud URLs. Retain unrelated game/folder entries,
favorites, play counts/history, emulator overrides, unknown fields and manual
metadata edits; update only mapped provider-owned fields with recorded ownership
and report conflicts rather than overwrite them. Persist R-Shop-only provenance
in its own records, not invented ES-DE rating semantics. Coordinate with ES-DE's
own writers and revalidate the file before publication; interruption/conflict
must leave a parseable last-good gamelist and a recoverable pending update.
Do not delete shared artwork when a ROM is removed. Do not create placeholder
ROMs, change ES-DE launch/scanning settings, or claim absent ROMs are launchable.

Acceptance: fixture plus Thor evidence for a remote-only title's metadata/artwork
refresh and ES-DE-compatible publication with zero ROM payload requests; valid
identity-based media reuse avoids redundant requests; ambiguous paths cannot
overwrite another edition. Preserve seeded ES-DE user/unknown fields and manual
edits. Cover changed remote metadata, interrupted publication, concurrent edits,
provider outage, storage loss/regrant and database rebuild from durable records.
Verify reinstall persistence using an expendable test package or isolated
fixture, never uninstalling the owner's valuable app as a test technique. A
fresh scoped scrape remains required by META-01; stale imports cannot satisfy it.

## 6. UI requirements

### UI-01 — Shared cover overlays

Feed cached nullable rating data into the shared cover component used by library,
per-system views and shelves. Render a small source-labelled score badge in the
UI, not burned into cover image files. Preserve title visibility, focus outline,
platform/favorite/achievement badges and download progress. No badge for unknown
or untrusted matches; stale and original-game scores must not look current or
hack-specific. Allow rating overlays to be disabled.

Compact source presentation authorized on 2026-10-04: use the bundled IGDB
service icon instead of the visible IGDB text in cover badges to reduce their
width. Preserve the full source name, score basis and provenance in semantics,
tooltip and details, and retain source text for providers without an approved
icon. Never fetch service icons while rendering cards. Verify offline decoding,
compact/large layout and unchanged score, stale/original/project distinctions.

Scope addition authorized on 2026-10-04: never leave a blank black cover square
while artwork is unresolved. Use bundled, consistently styled raster artwork
representing the original platform's physical media (cartridge, game card,
optical disc, UMD or another supported format) immediately during loading and
when artwork is missing, failed or unavailable offline. Use explicit supported
platform/media mappings, not the download provider or archive/container suffix:
a CHD or ZIP is not the original physical format. Prefer exact known media;
where a platform supports multiple formats and no release evidence identifies
one, use its generic media-family illustration, not a fabricated exact edition.
Unsupported/unknown mappings receive a consistent neutral game-media fallback.

Select one coherent licensed raster asset family, recording source/license and
required attribution; if existing artwork cannot cover the formats consistently,
use the image-generation tool with one shared style/reference. Do not draw or
generate the artwork manually with SVG, Canvas, code or similar mechanisms.
Preserve titles, focus, platform/favorite/achievement/rating/progress badges and
existing cover aspect ratios. A valid resolved cover replaces the fallback;
fallback selection must not initiate scraping, artwork or ROM network requests.

Acceptance: widget/golden tests for compact and large grids, selected/unselected
cards, missing covers, all existing badge combinations, long titles, stale scores
and unrated games; controller and touch proof on target device. Also verify
physical-media mappings, immediate loading/missing/error/offline fallback,
replacement by a resolved cover, and no extra requests or badge/title collisions
in the shared Library, console and shelf card callers on the Thor.

### UI-02 — Metadata controls and details

Scraping controls refinement authorized on 2026-10-11: replace the long action
button labels in the existing scraping workspace with compact conventional
playback icons for starting, pausing, resuming and retrying a search. Keep new
search and saved-search continuation distinct. Retain localized tooltips and
accessible names, visible disabled/focus states, touch targets of at least
48 logical pixels and controller activation. Preserve the current callbacks,
scope, saved job and provider concurrency/quota behavior. Verify focused
idle/running controls, compact layout and ordinary native UI without creating
a fresh full-library scrape solely for this visual check. This belongs to S7.

Plain-language review authorized on 2026-10-11: during S7, review the existing
file-comparison, metadata, save-backup and companion windows. Use familiar words
for actions, results and next steps; keep internal identifiers, hashes and error
codes in labelled technical details rather than the main message. Explain what
an action changes and what it preserves without presenting engineering checks as
user tasks. Preserve operation behavior, safeguards, localization and controller
access. Verify the revised wording in focused widget checks, including failure,
cancellation and conflict messages. This copy review does not activate S10 or S11.

Settings presentation rule reaffirmed on 2026-10-09: new settings work must not
recreate a single long scrolling form. Keep persistent left-hand section
navigation with independently scrollable focused content, following the metadata
settings pattern. This applies to SAVE-01 and subsequent CACHE-01 controls as
they are implemented; it does not open another ACTIVE stage. Preserve operation
state when changing sections and keep inactive controls out of focus traversal.
Owner reaffirmation, 2026-10-13: use concise action labels with recognizable
icons where useful; place explanations in the focused section, not inside long
sentence-buttons. Small decision dialogs may use named icon sections (for
example Source and Files); they must not recreate the long settings roll.

S7 navigation refinement (2026-10-08, user-authorized): replace the metadata
settings' single long scrolling form with persistent left-hand section navigation.
ScreenScraper and IGDB each have a focused provider page with a Credentials
button opening a secure editor dialog and a Scraping button opening its focused
workspace (console/game scope, saved jobs, refresh/pause/resume/retry, coverage,
latest-game preview and quota). Shared storage and ES-DE publication have their
own sections. Switching sections must not change provider credentials, recreate
a saved job or stop an active worker. Back closes the editor/workspace before
leaving settings. Preserve exact-game scope, controller/touch access, error and
reconnect actions, localization and compact-screen usability. Verify these
paths in focused widget checks and normal Thor UI without changing owner data.

S7 console browsing refinement (2026-10-08, user-authorized): the Library must
provide direct console tabs instead of treating the entire multi-console archive
as its default browsing grid. The global view is a console dashboard, not an
unbounded All games grid: show cached per-console catalogue-entry counts,
installed/downloadable/favorite counts and known source/managed-local storage.
Distinguish unknown size coverage from zero and source size from local disk use;
do not infer canonical game counts from filenames or initiate network/ROM scans
for metrics. Selecting a dashboard console opens its games. First entry opens
the dashboard; subsequent entry restores the last available console or dashboard.
Explicit cross-console search/filtered shortlists remain available. Installed, Favorites, shelves,
search and metadata filters operate within the selected console. Console scope
is applied before Top ranking, not as a post-Top filter with missing results.
Remember the selected scope across reopening; preserve existing filter and shelf
state, keep every available console reachable by touch and controller, and avoid
header/card overlap at compact and large sizes. Verify scope, persistence,
ranking intersections and normal Thor navigation without modifying ROMs.

S7 library refinement (2026-10-08, user-authorized): improve the tiny game-title
labels and present an exact local/cloud game as one stable selectable identity,
not duplicate cards or selectable local/cloud variants. Prefer its local file
when present and its cloud source when absent; retain metadata and favorites
across availability changes. Show a truthful SD-card/cloud availability icon
on the cover. Filename similarity alone cannot establish exact equivalence,
installation ownership or permission to remove an unmanaged file. This is
required unfinished S7 integration, not a later-stage deferral.

S7 availability lifecycle detail (2026-10-08): a source-less local scan observes
residency; it must not overwrite an existing exact object's cached cloud source,
rename or content version during an offline refresh fallback. Both ordinary and
bulk local enumeration must retain verified committed leaves below a mapped
containing root without exposing their enclosing directory as a legacy game.
These observations do not establish equivalence for unmanaged namesakes or
authorize adoption/removal. Preserve saved refresh requests and identity keys.

Exact unmanaged-copy evidence may reuse a normal metadata archive read only
when it verifies the complete container against the current Drive object's
trusted checksums and size, revalidates that object's account/source/version
binding, and returns the unchanged native file identity after read closure.
Persist that historical evidence separately from raw-member metadata and owned
installations. No extra ROM-body request is needed for this comparison. Raw-ROM
hashes, a filename match or an old observation alone cannot authorize current
availability, emulator grants, adoption or removal; current local identity and
artifact binding must be checked at the relevant consumer boundary.

S7 consumer detail: an exact read-only copy uses a distinct observation-bound
leaf URI within the existing content provider, never a fabricated installation.
Recheck the bounded latest byte evidence, current cached artifact/platform,
ownership reservations and pinned native object before handoff and every external
open. Reject changed, missing, superseded or ambiguous evidence. Grant read-only
access to the exact leaf only; the normal primary action opens a supported local
copy. Owned removal remains a separate freshly reviewed action. Persist favorite
and manual-shelf identity migration atomically and retain explicit unfavorites
through reload; do not rewrite immutable catalogue/refresh membership.

Add provider setup, refresh progress and re-scrape controls to existing settings
and game details, with accessible/localized labels. Keep the common detail model
and expose provenance, original scale, available vote count, match correction and
content tags. A score is advice, not permission to download/delete or a change to
the archive/device curation profiles.

The user approved white labels on darker-red primary filled buttons on
2026-10-04: use `#C62828` with white, retaining existing disabled/tonal styling
and the brighter accent used elsewhere. Verify normal and interaction-state
label contrast without changing authentication or refresh behavior.

User-requested scraping feedback (2026-10-06), delivered in the currently ACTIVE
S7 recheck: beneath the metadata progress report, show the most recently processed
game's title, platform and truthful lookup outcome with its parsed cover preview
when available. Refresh this display on a fixed three-second UI cadence, keeping
only the latest pending preview; the cadence must never control job completion,
cancellation, retry or provider requests. Label an unverified candidate as such;
do not promote preview facts into accepted identity, metadata or ranking. Use
provider-returned media and the existing bounded image/authentication path or an
exact current cached cover, with the physical-media fallback when unavailable.
Do not perform additional game lookups just to update the preview. Stop display
updates when the screen is disposed, without stopping the background job.

Descriptive preview detail (2026-10-06): show an already-returned synopsis with
the latest parsed cover, preferring the UI language, then English, then an
unqualified or available provider language. Keep it bounded and transient.
A sole unverified candidate's description remains explicitly unverified; it
must not publish a metadata record, classify an edition, or establish a score
or Top rank. Ambiguous or changed-identity outcomes cannot select a description.

Alongside the preview, expose ScreenScraper's reported daily request allowance,
used/remaining attempts and observation time, plus its separate failed-request
limit when supplied. Retain provenance for any locally reserved/decremented
budget instead of presenting it as a new provider observation. Missing quota
fields mean unknown, not unlimited; only an explicit documented unlimited
response may be labelled unlimited. Preserve provider rate/exhaustion enforcement
and never infer a daily reset from the device's local midnight.

Additional acceptance: focused worker/controller/widget checks demonstrate the
latest-result preview, fixed display cadence, disposal and provider/job isolation,
image failure/fallback and unverified-candidate labels; quota checks cover known,
missing, exhausted and stale observations. Verify the normal Thor feedback using
the real provider without altering ROMs, saved jobs, mappings or credentials.

Acceptance: coherent controller/touch navigation, no dead-end authentication UI,
clear pending/error states and a details view that explains the overlay's score.

### UI-03 — Integrated discovery filters

Expose the shared query through the existing filter/sort controls, not a new shop
or a separate catalogue workflow. Provide the independent `Hack`, `T-Eng`, `Dub`,
`Undub`, `Uncensor` and other content tags with any/all matching, genre and dynamic
best-rated limits of 10, 25, 50, 100 or All, alongside
existing filters. Preserve A-Z and unfiltered browsing as options. Label this
'Best rated in my collection' with its score basis and scope, rather than implying
a curated Top list or ranking of games outside the user's collection.

Within a console, the limit applies to that console. In the cross-system library,
it applies once across the currently selected scope and the UI must say so; do
not silently multiply the cap per console. Persist settings in their existing
view/system context, show active filters/result counts and provide Clear filters.
Manual shelf order remains unchanged unless a rating sort is explicitly selected.
Filters never install, retire or delete games and never alter cloud or device
Top profiles (including their franchise/sports eligibility rules).

Acceptance: controller/touch/widget tests for dynamic Top 10/25, independent tag combinations,
scope labels, empty/unrated results, clear/restore, manual shelves and identical
logic in library/per-system views. Overlays and filters ship in the same UI stage
after META-07 has passed, rather than requiring a second metadata implementation.

## 6a. Final live migration

### MIGRATE-01 — Fresh metadata and Top-25 offline sample on AYN Thor

After integrated feature verification, demonstrate fresh scoped metadata gathering
and a live on-demand round trip on the actual Thor. Do not require exhaustive
collection scraping or completion of a saved metadata job. Keep the best 25 canonical
games per console as the offline sample, using the same validated overall-score
and identity rules as META-05/META-07. Preserve required disc/bundle members; do
not count each disc as a game or add uncapped translation/hack/tag bonuses. Fewer
than 25 games are valid for smaller collections. Do not invent scores or treat
unrated games as poorly rated. The authorized cloud-only policy below separates
offline-sample selection from per-file recoverability and removal permission.

User clarification, 2026-10-10: Top 25 is an upper limit, not a quota. A smaller
reliably scored sample (for example nineteen games) needs no padding, fabricated
scores or wait for additional votes. Console outcomes are independent:
an unresolved console must not prevent eligible cleanup of another console.
Game Gear may be preserved in full because its storage cost is small. Record
preserved exceptions explicitly; do not use them as a whole-SD blocking gate.
This clarification does not waive exact cloud recovery, local identity,
save/settings preservation or the required fresh metadata work.

User authorization, 2026-10-11: unrated games may become cloud-only as well;
missing ratings are no longer a mandatory-local exception or a whole-console
cleanup blocker. This supersedes the previous preservation rule for missing or
insufficient score evidence only. Keep up to 25 valid ranked canonical games per
console, including every required member of those kept games and explicit pins.
Other exactly bound ROMs, including unrated games, may be removal candidates.
Incomplete rating coverage remains visible and must not manufacture rankings,
change score eligibility or automatically refill the sample with unrated games.
An unrelated unbound artifact must not veto planning for an exactly bound one;
unbound/ambiguous identities themselves remain preserved. This is authorization
for reviewed ROM removal, not formatting the SD card or deleting arbitrary files.
The owner's statement that everything is backed up is not per-file proof: all
current-byte, readable cloud-copy, restore-format, save/settings, journal and
no-refill requirements below remain mandatory. The disconnected device prevents
live inventory/revalidation/removal, not this offline policy implementation.

Inventory exact existing SD ROM paths and prove each removal candidate has an
identical, complete, readable cloud artifact (stable provider ID/version and
matching cryptographic digest), with a tested restore route for its format.
Do not upload, replace or delete H:/Drive originals. Existing unmanaged ROMs need
deliberate identity-checked adoption or an equally strict one-time migration
manifest; never infer ownership from a directory name. Revalidate local and cloud
identity immediately before each removal. Preserve changed files, unknown files,
missing cloud copies, saves, BIOS, emulator configuration and unrelated content.

Produce a private reviewed keep/remove/preserve manifest with game counts and
bytes; execute only its exact eligible paths after recovery and ranking gates
pass. Keep a durable per-file journal for interruption/restart. No recursive
game-folder wipes. Arrange the existing external sync policy so it cannot silently
refill removed games, without changing archival download profiles or broadening
this into a LoLSuite rewrite. Verify actual retained sets, free space and a restore
of a removed test game through R-Shop, then return that test to its planned state.

S7 PS1 recovery detail: use the existing owned installation/content-grant path
for standalone CHDs and the installed RetroArch PCSX ReARMed route. Only the
exact ready leaf receives a read grant; no directory, archive, CUE or bundle
support is inferred. Verify normal download, actual online/offline emulator
boot, owned removal and identical re-download in an isolated target. Preserve
original ROMs, emulator settings and existing save files.

S7 Dolphin recovery detail: retain the existing exact owned content URI for
emulator-ready GC/Wii files. Dolphin 2606 finishes its exported launcher before
its non-exported emulation activity opens the ROM, so an activity-owned intent
grant alone does not span the required workflow. Give only installed Dolphin an
explicit read grant for that exact preflight-validated installation URI. No
directory/prefix, write or persistable permission is granted; the provider still
rechecks durable ownership, publication and current native object on every open,
rejecting removed/changed installations. Prove each format/console's normal
download, online and cold offline boot, owned removal and identical usable
re-download in an isolated target before granting its migration eligibility.
GC RVZ proof is not Wii or other-format proof. Restore owner configuration and
preserve original ROMs, emulator settings and existing saves.

S7 PSP recovery detail: the current standalone PSP CHD collection uses the same
owned committed-leaf/document-shaped read grant with installed official PPSSPP.
Its exported Android VIEW route receives only the exact ready installation URI,
not a directory, writable/persistable grant or guessed local path. Recheck durable
ownership and standalone/no-bundle constraints before launch and external open.
Missing PPSSPP must report the emulator prerequisite, not imply a successful
boot. Prove normal download, online and fresh offline boot, exact owned removal
and identical re-download in an isolated destination. Do not infer PSP archive,
ISO/CSO/PBP or bundle recovery from this CHD proof; unresolved formats remain
preserved during migration. Preserve original ROMs and existing saves/settings.

S7 PS2 recovery detail: standalone PS2 CHDs use the existing owned committed-leaf
document read grant and installed NetherSX2's explicit EmulationActivity route.
Its bootPath receives only the exact owned content URI, not a guessed local path
or directory grant. Revalidate ownership and standalone/no-bundle constraints
before handoff and external open. The emulator's normal setup/import owns BIOS
configuration; R-Shop does not copy, obtain or mutate BIOS/settings. Verify normal
download, actual online and fresh offline boot, owned removal and identical
re-download in an isolated target. Missing emulator/BIOS remains a prerequisite,
not a boot claim. Unproved archive/ISO/bundle formats remain preserved.

S7 handheld archive recovery detail: extend the existing Game Boy single-member
7z route to explicitly mapped GBC/GBA installations. Reuse its pinned-descriptor
decoder, complete stream/CRC checks and exact owned document-leaf grant; require
one matching `.gbc` or `.gba` member, with the existing 16/32 MiB raw budgets.
Use installed RetroArch SameBoy for GB/GBC and mGBA for GBA. Preserve immutable
console mapping through queue, publication, crash recovery and offline reopen;
unknown/mixed mappings, wrong members and unsupported codecs/bundles remain
rejected. Prove each normal queue -> actual online/cold offline boot -> exact
owned removal -> identical re-download cycle in an isolated target before
approving that console's migration. Metadata identification alone is not proof
of restoration, ranking or removal eligibility. Preserve original saves/settings.

S7 Wii U recovery detail: prove the observed standalone WUA collection through
installed Cemu's exported EmulationActivity VIEW route and the existing exact
owned document-leaf read grant. Require current ready standalone ownership with
no dependencies, bundle owner or archive mapping before launch and external
open. Preserve URI flags and download/checksum/publication/removal gates. Prove
normal download, actual online and cold offline boot, owned removal and identical
re-download in an isolated destination. WUD/WUX/RPX, external bundles and other
formats remain unproved; do not add conversion, keys or emulator configuration
changes. This resolves existing DRIVE-06/MIGRATE-01 recovery scope, not a new stage.

Acceptance: representative actual-device fresh metadata evidence, not full-library
traversal; per-console retained Top-25
identities, all bundle members, before/after space, saved-data preservation and
cloud-restore evidence. Blocked/preserved exceptions remain explicit. Completion
requires no unresolved required migration work; do not call a partial cleanup
complete or publish private inventories in Git.

## 6b. Per-ROM companions (S8)

### COMPANION-01 — Linked Android application on the bottom display

Allow an explicit optional companion application association for each ROM/edition,
using its stable identity rather than a filename-only or console-wide association.
Provide select/change/clear controls in the existing game settings/details flow
and persist the association across restart and catalogue refresh. A ROM without
an association keeps ordinary emulator launching; companions are not mandatory.

Launching an installed, ready ROM with a companion opens that ROM in the chosen
emulator on the Thor's top display and the linked installed Android application
on the bottom display. Resolve actual display identities/capabilities rather
than assuming hardcoded display numbers. Preserve the established ROM URI grants,
emulator settings, saves and existing applications. Selecting a companion does
not install an APK or grant permission to kill other applications.

Report missing/unlaunchable companion apps, unavailable second displays and
rejected display placement truthfully; do not claim a successful pair when either
launch failed. Keep supported ordinary ROM launch available and avoid duplicate
launches from repeated activation. Do not add sleep-driven launch ordering,
require a PC/ADB during normal use or silently switch ROM/companion associations.

At S8 entry, inspect Cocoon Launcher's applicable source, revision and license
for its companion/display-launch mechanism. Verify Android behavior on the Thor
before choosing the implementation; reuse only license-compatible code.

Acceptance: association persistence and edition isolation; select/change/clear
controller/touch proof; actual Thor ROM on top plus linked APK on bottom;
independent associations for two ROMs; repeated launch, missing app, launch
rejection and unavailable-display coverage; ordinary launch without a companion;
save/settings preservation and both displays switched off after live testing.
Reconcile all S1-S11 requirements before overall completion. S8 being planned is
not implementation or acceptance evidence.

## 6c. Final original-media visual audit (S9)

### ART-01 — Complete supported physical-format coverage

After S8, audit the current supported-platform list against bundled fallback
artwork. Every cartridge-based console must resolve to a recognizable,
physically appropriate cartridge shape; consoles sharing that shape may share
an asset. Do not represent N64 with the generic handheld cartridge. Inspect the
older game-card, floppy and cassette families too, including materially distinct
disk formats where supported. Record the original formats and their evidence;
archive/container suffixes do not establish an original release medium.

Keep the same visual family. Source or generate missing raster shapes only when
the audit identifies a real supported-format gap; no hand-generated SVG/Canvas
illustrations. Preserve S5's immediate loading/error/offline fallback, valid-cover
replacement, badges/focus and bounded decode behavior. Mixed/unknown release
formats retain honest generic/neutral fallbacks rather than fabricated claims.

Acceptance: a complete platform-to-original-format-to-asset matrix for the then
supported systems, no unresolved cartridge or legacy-format gaps, provenance for
added assets, decoded/bundled/mapping checks and visual review of compact/large
cards on the Thor. Recheck cover replacement and badge/focus preservation, switch
both displays off, and reconcile the delivered requirements. Overall completion
also requires the subsequently authorized S10 save-backup and S11 managed-cache
stages.
S9 is required at final closure, but does not retroactively block earlier stages
or permit their existing acceptance criteria to be weakened.

## 6d. Emulator-aware save-backup sync (S10)

### SAVE-01 — Save and save-state backup without ROM mirroring

Owner extension, 2026-10-14: register Android package IDs as members of emulator
families through an editable JSON configuration, not a compiled package allowlist.
Deploy bundled defaults automatically to the shared, credential-free file
`/storage/emulated/0/RShop/config/emulator_families.json`. This file is authoritative
and editable inside and outside the app, without routine import/export steps.
Common registration fields have compact add/edit dialogs in Emulators; advanced
configuration stays in the file rather than a full JSON editor. Reload valid
external edits on file events and app resume/section entry. Preserve the last
valid configuration while an external save is incomplete or invalid; never
overwrite that file with fallback defaults. Reject stale in-app edits when the
file has changed. Added forks participate in installed-package queries and family
coverage without rebuilding. Preserve exact package/runtime identities and existing
save mappings/history; a family label is not permission, proof of an identical
save location or save-state compatibility. A new package must not inherit another
package's verified-runtime status. Reuse existing explicit root mappings for
custom/unresolved fork layouts rather than adding another sync engine. Invalid or
cancelled dialogs preserve the last valid configuration. Verify a file-added alias,
family classification, discovery, external reload, in-app persistence, restart
recovery and these preservation rules. Existing settings outside this feature are
not migrated by this change; future common dialogs can follow the same approach.
This belongs to ACTIVE S10; it does not activate S11/S12 or authorize new emulator
installation, save mutation or an external release.

S10 implementation detail: optional `saveRoots` in each shared-file package
registration describe named, console-scoped `SaveRootConfiguration` presets.
`{package}` binds a preset to its registered package and `{romStem}` retains the
existing exact-ROM filename expansion. Common settings offer a compact chooser
of installed packages' matching presets, not a path-rule editor. Choosing a
preset uses the existing joined remapping/persistence path; discovery or file
editing alone never changes an enabled game's binding or grants file access.
Registration edits preserve these advanced fields. Existing import remains a
compatibility route, not a required step for shared-file presets. Permit explicit
file/group selection at an emulator's private `files` root as well as its children;
other app roots, settings, credentials, ROMs and unselected members stay excluded.

Owner execution correction, 2026-10-13: the root-backed filesystem pipeline is
emulator agnostic. Deliver installed-emulator coverage through declarative
configuration of save roots, exact game/file associations, required groups and
save/state compatibility. Reuse the existing watch, coherent capture, Drive
generation/conflict and restore/rollback machinery. Add specialized resolution
only when a concrete layout/configuration cannot be expressed by those rules;
do not build a separate sync implementation or demand a separate live acceptance
campaign for every emulator family. The coverage target remains most installed
ROM emulators; missing configuration is implementation work, not justification
for eight independent pipelines. A root transport alone does not resolve save
locations outside the ROM directory: finish that shared configuration path.
Reconcile existing applicable recovery evidence before adding checks. Keep
conflict preservation, interrupted-write/last-good recovery and correct restore
destinations; do not add speculative edge-case or gameplay checks as closure gates.
The owner assigns touch/controller interaction and layout verification to S12,
including save-management settings. S10 retains functional settings/job wiring
and sectioned menus, but no further mature-layout/input acceptance campaign.
This explicitly supersedes the per-family implementation/live-proof reading and
S10 touch/controller requirements below; it does not waive backup correctness.

Owner scope clarification, 2026-10-12: Windows compatibility apps such as
GameNative and WinNative, and similar PC execution environments, are outside
this ROM-emulator save-sync feature. They are not required save-coverage routes
or S10 acceptance blockers. Starboard runs the PortMaster PC-port catalogue and
is also excluded on this basis. Keep ROM emulators and ROM-derived engines in
scope; do not interpret this exclusion as permission to remove apps or data.

Owner scope correction, 2026-10-14: S10 covers ROM games selectable in R-Shop
and their emulator save workflows, not arbitrary installed APKs. Standalone game
ports such as Ship of Harkinian are not ROM emulators. Exclude standalone ports,
unrelated launchers and companion APKs from required emulator coverage, bundled
save presets and S10 advancement blockers. Preserve all those apps and their
data. This supersedes the earlier ROM-derived-engine inclusion and the broad
installed-app coverage interpretation; do not add port support or live campaigns
to postpone S11. Retain editable emulator-family registration and generic save
configuration for actual ROM-emulator use, including the requested fork aliases.

Acceptance scope revised by the user on 2026-10-09: a restored save must be
published at the location the configured emulator expects. Verify the destination
binding and completed file write; gameplay, in-emulator save loading and deep
save-content inspection are not acceptance gates. The user will report later
emulator-use issues. This replaces the former emulator-load proof requirement,
not the backup/write boundaries, preservation or overwrite safeguards below.
The user's accompanying condition explicitly retains conflict handling and its
verification: divergent local/cloud generations must preserve both versions and
require an explicit resolution choice. Never silently overwrite the remote
generation or select a winner solely by timestamp. Skipping deep save-content
checks does not waive conflict, last-good recovery or overwrite-safety checks.

Add backup sync to R-Shop's normal settings and game/emulator workflow. As new
controls are added, keep settings in persistent left-hand
section navigation rather than one long scrolling form (user instruction,
2026-10-09). Separate backup-area setup, game backup, restore/conflicts and
status. Only the selected section's controls are visible/focusable; section
changes preserve the resolved save association and running operation. Reuse
the metadata settings' section-navigation pattern. Preserve mapping and operation
state across section changes; S12 owns responsive layout and touch/controller
verification under the owner's execution correction above.
At stage entry, audit the emulators installed on the Thor and their supported save-memory
and save-state locations, formats and permission routes. Provide a visible
per-emulator coverage matrix and resolved save-path associations; do not
claim RetroArch-only coverage is sufficient. Start with a real RetroArch plus
standalone-emulator vertical slice, then implement the remaining accessible
installed-emulator routes. Use deterministic emulator configuration and installed
package evidence to discover standard save locations automatically; allow explicit
mapping for custom or ambiguous locations, not as a blanket setup requirement.
Owner clarification, 2026-10-12: do not ask the user to confirm a save belongs to
the game when the installed ROM/document identity and emulator naming/configuration
already resolve the exact association. Select that save automatically, without a
redundant file dropdown or ownership checkbox. Keep backup opt-in and explicit
restore/conflict choices. Manual mapping remains only for unresolved/custom or
ambiguous layouts; a display-title or first-file guess is not an exact association.
An unresolved or changed association must not enable backup of another game's save.
Owner authorization, 2026-10-12: the Thor is rooted and root access may be used
where it improves save tracking, access, restoration, reliability or performance.
Do not classify protected emulator saves as unsupported merely because ordinary
Android access fails, or restrict root to manually mapped paths. Implement the
appropriate root-assisted route, including emulator-aware discovery and watching,
without treating ordinary-access failure or manual mapping as prerequisites for
root use. Select the direct or root-assisted route on demonstrated correctness,
reliability and performance, and report actual root-grant failures. The owner's
clarification on 2026-10-12 requires feature-complete save support rather than
self-imposed access limitations. ADB is a development tool, not a normal-use
runtime dependency.
Root access does not waive coherent snapshots, edition/format association,
conflict preservation, completed-write verification or the save-only boundary.
Owner clarification, 2026-10-12: root must simplify features rather than introduce
extra emulator coordination. Save backup must use filesystem writer/completion
evidence and consistent capture, without requiring an emulator status reply or
closing the game. Reuse the existing root writable-handle census and mutation
guard. Keep restore's independent protection against overwriting saves in use;
timestamps detect changes but do not choose conflict winners.
Protected or unidentifiable storage remains unresolved only after investigating
the available ordinary, root and export/import routes; record the concrete reason.
The user's coverage target is most installed emulators, not just the initial
pair. Reconcile the full installed package inventory, including differently named
forks and multi-core/embedded emulators. Resolve accessible save locations through
the shared configuration pipeline and verify its integrated behavior; record
save and state configuration coverage separately, with
the exact permission/export limitation for any unsupported route. An uninvestigated
route is unfinished work, not a justified unsupported classification. Refresh the
inventory at S10 entry and closure rather than freeze today's installed apps.

Owner extension, 2026-10-13: include ROM companion backup, not only save files.
Game-generated screenshots, caches and other related derived files may belong
to the same ROM's recoverable backup. Files created or changed in its game folder
during execution are automatic association evidence; do not reject a related
file merely because it is not a battery save. Keep companions distinguishable
from saves and version-sensitive states on restoration, and preserve conflict
handling rather than blindly replacing current files. Reuse the existing
bounded, coherent, digest-verified backup pipeline; do not create a second sync
engine. This extends S10, not ROM/SD mirroring: ROM binaries, BIOS, credentials
and unrelated/shared application data remain excluded. Exact configured naming
and the active ROM association disambiguate shared console folders.

Owner cross-device direction, 2026-10-13: retain one ROM identity with separate
device-specific companion/save histories. Normal reconciliation uses the current
device's validated history. When none is validated for this device, or another
device offers more up-to-date data, suggest a cross-device import rather than
silently applying it. Show the source device and selectable files or indivisible
required groups, with choices to associate/import or ignore. Persist those
choices per ROM/device and expose the same dialog from that ROM's menu whenever
cross-device data is available, so the owner can revise mistakes or preferences.
Recheck file identity/digests, destination and state/cache compatibility on import;
timestamps are suggestion evidence, never conflict-resolution authority. Preserve
both divergent versions and the existing rollback boundary. This changes the
default cross-device reconciliation policy, not the shared ROM catalogue identity.

Bind backups to the account, device, emulator/core, console and reviewed
game/edition identity. Separate portable battery/in-game saves from save states;
record emulator/core and state-format compatibility rather than restore an
incompatible state into another emulator. Unknown associations remain unresolved.
Include required related save files as a group, not ROMs, BIOS, shared shaders, arbitrary
app data, credentials or emulator settings. Custom paths require explicit mapping
and the same file/identity safeguards; never scan and upload the entire SD card.

Use a dedicated Google Drive backup area with separately consented, least-privilege
write access to app-created/explicitly authorized backup files (initial candidate
`drive.file`, subject to actual native verification). A folder selection alone
does not authorize all existing descendants. Keep the ROM provider read-only and
enforce the backup boundary in code even if an account grant includes both scopes.
No public sharing, full-Drive write scope, ROM upload or cloud-original deletion.
Keep existing external sync configuration untouched until the authorized
verified handover; do not import its secrets or silently alter its jobs while
implementing the replacement.

After explicit enablement, back up changed saves through persistent bounded work,
including emulator-return and Android-supported background synchronization.
For a mapped, enabled game launched through R-Shop, reconcile compatible local
and cloud generations before launch: restore the cloud version only when the
local/cloud ancestry and bytes permit it, and require a choice for divergence.
Arm the exact mapped save-file watch before handing off to the emulator. File
changes mark that game's backup pending; they do not by themselves prove a
coherent snapshot or authorize restore while the emulator is writing. Upload
the complete group at its reviewed writer-completion boundary during gameplay
when supported, otherwise after safe completion. Persist pending work and use
startup/return and Android-supported background checks to recover missed events
or process death. Do not describe the periodic check alone as a file watchdog.
Expose per-emulator/game progress, last verified backup and permission/offline/
quota errors. Capture stable file identities and complete coherent groups without
killing an emulator or using an arbitrary delay as proof that writing finished.
Stream digests, validate uploaded bytes and publish only a complete recoverable
generation. Cancellation, interrupted upload, changed source or revoked access
must preserve the last-good backup and resume without duplicate workers.

Owner clarification, 2026-10-13: the Thor can lose Wi-Fi while playing or when
locked. Offline play must remain available with the installed ROM. Durably queue
enabled save/companion changes and resume through Android's network-constrained
scheduling when connectivity returns, including after process death. Do not mark
an unsuccessful transfer handled. Each resumed publication must freshly discover
remote generations and reconcile them against the recorded local base; a cached
cloud listing or a newer timestamp must never authorize overwrite. Preserve both
branches on divergence and expose the existing explicit conflict choice. Network
loss is pending work, not evidence that the account needs signing in again.

Provide an explicit restore path, also discoverable when installing a game on
demand. Verify cloud identity/digests, compatible formats and destination grants
before atomic local publication. Preserve the current local generation for a
defined rollback procedure. Use recorded ancestry/digests, not timestamps alone,
to reconcile divergent local/cloud saves; surface conflicts for explicit choice.
Never silently overwrite a newer save, propagate local/cloud deletions, or remove
backups when a ROM/source is removed or the app is uninstalled. Retained versions
must be independently discoverable after reconnect/reinstall. Version pruning is
not authorized by this scope; do not add unlimited polling or a general sync engine.

Acceptance: native Thor backup/download/digest verification and completed
restoration at the configured emulator's expected save location for RetroArch
and a standalone emulator, followed by the installed-emulator coverage audit. Demonstrate save
versus state compatibility, multiple ROM/edition isolation, changed files/groups,
conflicts, offline/relaunch/cancellation/revocation and lost/regranted storage.
Prove last-good recovery after interrupted publication and reconnect/reinstall
with expendable fixtures, without uninstalling the owner's app or damaging real
saves. Reuse applicable inspected results rather than repeating every recovery
case per emulator. Verify no ROM/BIOS/settings transfers or archive writes.
Functional setup, status and restore remain wired; S12 owns their touch/controller
and layout verification. After these replacement criteria pass,
resolve the old device sync application's exact package and the scheduled task's
exact identity by its `sync-retrobat-saves.ps1` action. Join any active old sync
operation safely before handover; do not terminate an in-progress write blindly.
Uninstall only that package, stop/disable only that task, and verify package
absence, task disabled/not running and a subsequent working R-Shop save backup
and restore to the expected save location. Preserve existing save files/cloud backup data and
the laptop script; unrelated apps/tasks remain unchanged. Record evidence and
switch both displays off before S1-S10 reconciliation. S11 remains required for
overall completion. If exact target
identity is ambiguous, resolve it before removal; do not guess from display names.

## 6e. Configurable managed ROM cache (S11)

### CACHE-01 — Persistence window, rotation queue and console scope

On-demand installations must not silently become an indefinitely accumulating
permanent library. Add a normal Settings -> ROM cache section, with accessible
controller/touch controls and credential-free configuration persistence/export.
Keep this policy distinct from download queue concurrency, archival Top lists,
metadata filters and the one-time MIGRATE-01 operation. S11 is the delivery owner;
do not start it while S7-S10 has an ACTIVE stage. Reuse the existing owned
installation and durable removal workflow rather than a second deletion engine.

Settings must expose:

- Automatic managed-cache cleanup enablement and an explicit keep-until-manually-
  removed choice. Upgrade must not silently authorize eviction of pre-existing
  unmanaged files or overwrite saved policy. Ordinary initial cache configuration
  makes its automatic removal effects clear; it is not a development approval gate.
- A configurable persistence window in days since the last recorded successful
  R-Shop emulator handoff, falling back to verified installation completion for a
  never-launched game. Include explicit Never and custom-duration choices. Show
  the usage basis: launches outside R-Shop may not be observed; file modification,
  directory presence, metadata browsing or a failed launch is not evidence of use.
  Unknown usage history must not be advertised as verified inactivity.
- Rotation queue size (maximum eligible unpinned games), eviction order (least
  recently used by default or first installed/first out), and an optional byte
  budget. Count one installed game/edition group with its complete required
  bundle, not separate discs. Show actual eligible game count and bytes. A byte
  budget prevents a count-only policy from treating tiny cartridges and large
  optical games as equivalent storage demands.
- Scope: one Unified pool across configured consoles, or independent Per-console
  pools. Unified limits apply once to the combined pool; per-console limits apply
  separately and allow console-specific duration/queue/budget settings with clear
  inheritance from defaults. Changing mode retains inactive settings and never
  silently reinterprets a global limit as a multiplied per-console allowance.
- Per-game pin/unpin and clear protection/status/reason labels. Keep the approved
  Top-25 offline sample and explicitly pinned games outside the rotation queue.
  Protected bytes remain visible in total SD usage and cannot be purged to meet a
  budget. Top protection uses the existing validated ranking semantics; an
  incomplete ranking does not supply new removal authority for legacy files.

Expiry and capacity are independent configured eligibility triggers: the window
can make an unused unpinned install due for cleanup even below the queue limit;
exceeding a queue/byte budget chooses eligible unpinned victims in the configured
order even before their age window expires. Never disables age expiry, not an
independently enabled capacity rule. Explain this in Settings. Resolve ties by
stable installation identity. Show the effective scope, protected/unpinned counts,
bytes, next due candidates and blocked reasons before policy activation/change.

Only exact currently owned, unchanged, complete and demonstrably recoverable
local ROM installations may be rotated. Revalidate the exact current cloud
identity/version, readable complete copy and cryptographic integrity immediately
before removal; retain the proven format-specific restore route. Offline, revoked
access, missing/stale/truncated cloud data, changed local bytes, ambiguous identity
or an unproved format preserves the file and reports why cleanup is blocked.
No guessed folder deletion, unmanaged adoption, source failover by name or cloud
write follows from enabling the policy. Preserve saves/states, BIOS, emulator
settings, metadata/artwork, favorites, credentials and remote catalogue entries.

Never evict a pinned/protected, actively launched/in-use, transferring, verifying,
publishing or removing installation, or partially remove a required bundle. Join
and serialize decisions with existing ownership/lifecycle operations. If safe
space cannot be reclaimed, report the unmet limit or pause the new download; do
not delete protected/ambiguous data, overpromise available space or cancel another
operation merely to satisfy a budget. Recheck policy, protection and identity at
execution, not only when a candidate list was calculated. Record durable per-
installation decisions and outcomes so restart/cancellation cannot double-delete
or lose the last truthful installed state. Scope/configuration changes are not
permission to bypass these checks.

Reconcile cleanup on normal application/queue/emulator-return events and through
legitimate Android background scheduling when needed for the selected persistence
window. Configured retention expiry is a product requirement, not a lifecycle
timeout: use actual completion/cancellation signals and framework scheduling,
never arbitrary sleeps, polling races or deadline-based lock stealing. Record
last-use/protection/policy state durably and evaluate age boundaries against an
explicit clock; clock anomalies must not accidentally purge an installation.

Acceptance: focused policy/configuration/migration tests and controller/touch
Settings proof cover custom/Never durations, exact expiry boundary, successful
versus failed handoff and unknown/external usage, LRU/FIFO/ties, game-versus-disc
counting, queue/byte limits, unified versus per-console isolation, inheritance,
scope changes, pins/Top-25 protection and oversized protected samples. Verify
offline/revoked/missing/changed cloud and local files, active-use/transfer races,
bundle atomicity, cancellation/restart and storage loss without save or cloud
mutation. Prove on Thor: configure policy -> normal owned test downloads -> actual
usage -> deterministic expiry/capacity-driven rotation -> remote entry/metadata
still available -> identical re-download and usable emulator launch. Use isolated
test destinations; restore owner configuration and switch both screens off.
Do not count manual deletion, unit fixtures or a displayed Settings form as proof
of automatic native rotation. Reconcile S1-S11 before overall completion.

## 6f. 3D physical-media frontend (S12)

Planning request, 2026-10-12: review the owner's conversation "Identify AYN
Thor Frontends" and consider an S12 task. Record the candidate in
[S12_FRONTEND_PROPOSAL.md](S12_FRONTEND_PROPOSAL.md). The owner's direction is a
modern, Socket-inspired frontend retaining R-Shop's red theme, using actual 3D
physical-media models and animations rather than scraped cartridge pictures.

S12's earlier COMPLETE claim is superseded by the owner's 2026-10-14 coverage
correction and the current console ledger. S10/S11 remain closed. The owner's
2026-10-13 objective update authorizes
implementation of the recorded FRONTEND-01 contract after S10/S11. Assistant
suggestions in the source conversation remain design candidates, not verified
technical facts. Owner update, 2026-10-13: use the supplied Socket August APK
(`D:/Downloads/Android/socket_release_0.3.2.apk`) as the concrete reference and
reverse engineer its relevant rendering/assets/animations as far as needed to
reproduce the physical-media experience. Models and animations must match the
reference, not merely depict the same media type. Private inspection/extraction
is authorized; public redistribution still needs appropriate asset/code rights.
An independent adaptation is allowed, provided visual and motion fidelity is
verified against the APK. The owner has now supplied version 0.7.0 beside 0.3.2;
use its hash-bound record in the proposal as the final reference, retaining
0.3.2 findings as historical evidence. No purchase is needed for reference access.
Missing or not-yet-scraped artwork uses the same 3D media with a handwritten
game-title sticker, resembling a homemade/knock-off label. Vary sticker colors
across games using a stable readable palette; do not flicker on rebuild or
change the underlying game identity. Replace the fallback when artwork resolves.
Here artwork means the physical-media label texture, not box art. Preserve that
role distinction through provider selection, durable cache, detail and selected
library preview; verify actual texture rendering and box-cover rejection.
Apply these design features within the existing main-screen frontend, keeping
its navigation, identity and workflows. Bottom-screen rendering is not an S12
requirement, and its absence in Socket is not a blocker. Preserve S8 companion
launching without introducing a second frontend or launch pipeline.
Select the renderer from the required real vertical slice. S12 is the
sole ACTIVE stage during implementation; its frontend criteria did not add acceptance
gates to S10/S11. Overall completion now requires S1-S13 reconciliation.
Owner workflow clarification, 2026-10-13: use `ui-diagnostics-first` in S12.
Build bounded debug-only real-action, measured-tree, resolution and event-driven
readiness evidence into the new frontend work, reusing the actual Flutter stack.
Retain targeted visual/motion verification; do not retrofit the mature layout
or start S12 instrumentation while S10/S11 remain unfinished.

Owner scheduling correction, 2026-10-13: S12 also owns the remaining
touch/controller and responsive-layout acceptance for save-management settings
and controls. Verify setup, status, restore/conflict choice and section navigation
through real UI actions while preserving mapping and running-job state. This
required S12 work is independent of S10's filesystem/Drive correctness and legacy
sync handover; do not reopen mature-layout/input work as an S10 closure gate.

## 7. Quality and delivery requirements

### QA-01 — Deterministic resource-safe verification

Use small deterministic fixtures and one test workload at a time. Do not use
timeouts/sleeps as lifecycle, cancellation or success mechanisms. Protocol-mandated
timeouts and provider retry-after delays stay at their transport boundary.
Bound retries and preserve state when exhausted; no spin on unavailable work.
Record process/resource evidence for large-catalogue and large-transfer tests.

For remaining Windows verification, the supervising process must acquire
`Local\Darka.AndroidGradleBuildGate` before checking wrapper clients, Android
Studio builds, daemon identities, connections and lifecycle logs. Retain it
through any wait and the Gradle command's confirmed exit. Active or ambiguous
builds must finish without interruption; neither an abandoned mutex, low CPU nor
an old log proves completion. The Local mutex covers cooperating launchers in
the current Windows session, not uncoordinated external launchers.
Start with two workers, no parallel projects and explicit 3 GB Gradle/separate
Kotlin heaps, preserving other required JVM arguments. Assess the actual plugin
versions before using in-process Kotlin; limit test forks and native build jobs.
Raise only a diagnosed insufficient budget, and record observed effective
settings, actual gate acquisition and any memory failure with the next required
focused verification. Do not modify another task's configuration or interrupt
its build to enforce this constraint.

### QA-04 — Installed Gradle 9.x maintenance

Authorized on 2026-10-11: review and upgrade this project's Android build to
Gradle newer than 9.0, preferring a distribution already available on this host.
Select a coherent Gradle/Kotlin/AGP/JDK/Flutter combination, pin the official
distribution checksum, preserve application/signing identity and the existing
QA-01 resource limits. Make only build compatibility changes; no device install,
publication, SD migration, global Flutter SDK change or shared-cache cleanup.
Acceptance: actual gated debug APK assembly and Android JVM tests pass on the
selected installed distribution; inspect effective memory/concurrency settings
and record remaining warnings, then commit. The bounded maintenance stage and
evidence are in TOOLCHAIN_UPGRADE.md; it does not close any product stage.

### QA-02 — Regression and end-to-end evidence

Cover existing file providers, source merge/configuration, queue persistence,
metadata migrations, cover performance and controller navigation. Demonstrate
the two features together with no RomM/PC dependency, an offline relaunch and
save-safe local removal. Tests must not upload/download a real library by default.
Use synthetic/homebrew or explicitly authorized test content for live proof.

Owner-directed final pre-production check, 2026-10-12: use Pokémon Unbound
(the hack ROM, not a substituted base Pokémon game) with DualDex as its linked
companion on the Thor. After the required implementation stages, exercise the
normal Drive catalogue -> download -> verified local installation -> game detail
and available metadata/artwork -> emulator launch on the top display with DualDex
on the bottom. Confirm one game identity across cloud/local residency and the
Hack tag; missing hack-specific scores must remain truthful. Exclude save sync
from this particular smoke test, preserving existing backups and opt-in settings;
the owner will test that gameplay flow manually. This does not reopen exhaustive
scraping, waive the existing SAVE-01 implementation criteria, or authorize release.
Record the actual result and switch both displays off after testing.

Owner acceptance clarification, 2026-10-12: the Unbound workflow is verified;
RetroArch launch is sufficient for this smoke test. Do not reopen it for
DualDex connection, parsing or internal behavior: DualDex is a separate project.
This acceptance does not remove R-Shop's general metadata or save requirements.

### QA-03 — Privacy, scope and delivery gates

No account creation/consent, public sharing, cloud writes, SD cleanup or live
deployment during preparation. Never commit private file inventories, account
data or credentials. Keep a separate stable signing identity before any device
test build; do not uninstall or overwrite a differently signed upstream app.
Build/install debug artifacts only when live testing is authorized/required by
the implementation outcome. No release or pre-release without explicit request.

Release identity decision (2026-10-02): retain the upstream APK filename and
`R-Shop` application display name. Distinguish the fork only by its custom Android
application ID (`com.darkaxt.rshop`). The isolated development variant may retain
its debug suffix/label. This naming requirement does not authorize a release.
Acceptance: inspect the processed release manifest for the display name and
package ID; preserve the existing APK naming route without a fork-specific rename.

### QA-04 — Specification reconciliation

Every requirement must map to a stage with evidence and status. Reconcile the
authoritative specification after each stage. A required gap is a blocker or
tracked deferral with an owner stage, never silently removed. Implementation
completion requires fresh integrated verification and zero unresolved required
blockers/deferrals. Preparation completion is not feature completion.

## 8. Non-goals for this scope

### Authorized release handover — 2026-10-14

The owner now authorizes a signed GitHub release, ObtainX registration, installing
that published APK on Thor, removing this fork's debug app and restoring the
existing Google Drive sources and required API credentials. Preserve ROMs, saves,
shared metadata and reusable configuration before debug removal. Never distribute
user credentials, signing secrets, private inventories or tokens. Configure the
production package/signer for Google OAuth and verify real catalogue access;
do not transfer debug authorization tokens as production credentials. Leave
ScreenScraper collection jobs stopped for the owner to run. Keep the upstream APK
filename/display name and custom package ID. Independently download the release
and verify source/tag, digest, size and signer before deployment. Verify updater
tracking, restored settings, required permissions and both screens off afterward.

Compact delivery stages: R1 signed publication ACTIVE; R2 published-APK install,
configuration and debug removal NOT STARTED; R3 integrated handover/cleanup and
remote verification NOT STARTED. Only one is ACTIVE at a time. This adds delivery
to the completed S0-S12 implementation; it does not reopen their accepted scope.

- Streaming ROM content directly into emulators; games are downloaded first.
- ROM/BIOS uploads, archive mutation, remote deletion and public share-link
  download workarounds. SAVE-01's separately authorized save-backup uploads are
  the sole write exception; there is no SD-card or arbitrary-folder mirroring.
- Android CHD/media conversion, a general downloader rewrite, or new ROM sites.
- Rewriting LoLSuite or changing archival Top lists. The explicit one-time Top-25
  migration and separately configured CACHE-01 local rotation are in scope;
  neither authorizes arbitrary SD cleanup or ROM/cloud mirroring.
- Reusing outdated scraped files as the new metadata baseline.
- A recommendation engine or replacement for curated archive/device Top lists.
  Metadata-backed browsing filters and the score-source remediation required by
  META-05 are in scope; speculative unrelated provider expansion is not.
- Mandatory server deployment, RomM installation, public app publication, iOS or
  desktop Drive authentication in the first Android feature scope.

## 9. External constraints and evidence

These sources establish API capabilities, not proof that this fork works.

- [Drive scopes](https://developers.google.com/workspace/drive/api/guides/api-specific-auth):
  read-only versus per-file authorization and scope classification.
- [Android authorization](https://developer.android.com/identity/authorization):
  native authorization/renewal; package and signer setup must be validated.
- [Drive file resource](https://developers.google.com/workspace/drive/api/reference/rest/v3/files)
  and [media downloads](https://developers.google.com/workspace/drive/api/guides/manage-downloads):
  IDs, binary metadata/checksums, download capability and partial downloads.
- [ScreenScraper API v2](https://www.screenscraper.fr/webapi2.php): developer/user
  authentication, game identification, 20-point score and account quota fields.
- [IGDB API](https://api-docs.igdb.com/#game): critic/community aggregate fields
  and rating counts, if needed to meet the score-reliability gate.
- [Upstream source](https://github.com/AverageConsumer/R-Shop/tree/d615f87277617cbf3a12a6445b3c71d42cf72539):
  the verified code baseline. See [implementation plan](IMPLEMENTATION_PLAN.md)
  for extension points and the [frozen ledger](IMPLEMENTATION_STATUS.md) for evidence up to November 2026.
