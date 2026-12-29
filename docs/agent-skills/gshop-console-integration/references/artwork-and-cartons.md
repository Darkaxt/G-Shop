# Artwork sources, bindings and cartons

Read together with the core `SKILL.md`; where an older sentence here conflicts with its
"Current owner rulings", the ruling wins.

## Identities and source media

Bind actual ROM/revision identities separately from physical hardware, cartridge
families and carton printings. Inventory required models, labels, textures,
accessories, controllers, displays and animations. Check original sources and
private receipts; retain their hashes, artwork and attribution. Never publish ROM
inventories, private models/artwork or credentials with application changes.
Use the recorded source path to retain distinct media families, including GBA
Multiboot/e-Reader/Play-Yan, explicitly marked firmware and Disk System/Network
System/Family BASIC tapes inside NES. A raw-program match can establish
game information without establishing a cartridge, label or carton for that source.
Inspect actual archive members when the decoder rejects a source. The e-Reader
folder can contain multi-strip `.raw` cards and multi-member `.sav` memory-dump
collections; neither is an ordinary cartridge ROM. A decoder rejection is not
proof of archive corruption or provider/resource absence. Preserve exact container
hashes, independent archive CRC results and the actual unsupported format/budget
reason without changing the original checkpoint or silently widening its budget.

## Sources and carton reconstruction

Source authority (SOURCE-CANONICAL-01, 2026-11-24): `E:/R-Shop Reference Assets/NintAndBox`
is canonical for every Nintendo game it covers; LaunchBox and ScreenScraper are
fallbacks only for games, editions or roles it does not cover. Never replace an
available NintAndBox resource with a provider image on quality or size grounds.

For cartons, preserve reviewed NintAndBox dump panels and applicable public
low-resolution .es donor previews. For needed/replacement artwork faces request
both LaunchBox and ScreenScraper, then choose the better compatible image per role.
Provider order and pixel dimensions alone do not establish quality. Retain both
candidates/hashes, selection reasons and required visual review; see section 3
of the pipeline reference (`console-integration-pipeline.md`). Keep support-label textures separate from images of
complete cartridges.
Exact title matching must retain meaningful suffix operators and numeric minus
signs: `Final Fantasy ++`, `Super Mario Bros. 3 +` and `Super Mario Bros. -2`
are distinct candidates. Preserve ordinary spaced compilation joins and verify
both positive matches and collision rejection against the actual provider index.
Keep non-Latin title text and modification suffixes during accent folding. Loose
retrieval keys may nominate candidates, but canonical disambiguation must retain
word boundaries: `Castle Quest`/`Castlequest` and `Final Fantasy III`/`Final Fantasy
I•II` can identify different games. Do not erase a Chinese/Japanese suffix and
then classify the resulting collision as missing artwork. Recheck the full
retained manifest after matching changes, preserve prior outcomes and source
hashes, and carry changed candidates through per-role review and normal delivery.
A Famicom `HVC` hardware code does not overwrite an explicit Asian export
printing region. Keep hardware-family compatibility separate from source-region
provenance; verify catalogue metadata independently of unchanged model hashes.
A provider-reported raw hash match can still carry erroneous game identity.
Check concrete contradictory volume/sequel printing against the requested ROM
and localized provider names. Preserve that source response; do not silently
change its provider ID from an artwork match. Hold the affected metadata and
physical resources using source-hash-bound reviewed exclusions in desktop import
preparation. Retain the original checkpoint and count the hold separately from
provider absence. Review per-role images even when their declared type is correct:
a source labelled as a back scan may actually be a rendered 3D front. Prefer a
verified flat alternative and correct upright orientation through the same
hash-bound gallery and carton panel mapping.
Reject blank/transparent provider placeholders before source selection; a valid
PNG and a successful media request do not prove printed artwork. Preserve the
rejected hash and try the acquired alternative. Deliberately reconstructed plain
faces are separate, explicitly derived resources under the existing carton policy.
Carry the selected face through donor composition. Never reselect by provider
there; resolve distinct competing English faces upstream before composition.
Inspect actual title/key art and descriptive/barcode faces against their assigned
front/back roles, even for a retained donor. Correct a proven role reversal with
source-hash-bound mapping evidence, preserving original panels and receipts; do
not infer roles from provider order, text density or platform-name mentions alone.
Consider front, back, spine and unfolded texture roles. A missing dump model or
same-region catalogue binding is not evidence that no box can be produced.
Inspect the original archive and retained model/panel catalogue as well as any
partial extraction. A regional or non-English same-game carton remains a valid
donor for the already-approved GBA composition: retain its geometry, sides and
flaps, replace the necessary front/back with the better matched English
LaunchBox/ScreenScraper art, and reuse the existing collector colour-correction path.
Check independently observed dark and fine bright printing as well as overall
correspondence: changed regional branding must not wash out black ink or darken
white lettering. Preserve unblurred fine-detail evidence; a downsampled fit can
erase the small glyphs that disprove the proposed global cast.
Reject an uncorroborated global fit, preserve original replacement colours and
re-review affected retained derivatives before import or promotion. No selective
repaint or local donor-pixel copying. Keep the actual Sapphire reference control.
Read section 4 of the pipeline reference for its source-selection and colour
checks. Do not reject that donor solely because its language/printing differs,
build a lower-fidelity flat-art box first, or request that approval again.
The established best-effort reconstruction approval permits available flat art,
coherent spine reuse and plain colour-matched absent faces, with per-face
provenance. It does not establish six original scans or authorize a wrong game's
printing or claim a composite is an original exact-region SKU. Apply those
existing permissions before invoking the resource gate; do
not ask the owner to approve it again. Trace fixable acquisition/binding/rendering
omissions before reporting a genuine source gap.
Check provider-declared alternate names as well as canonical titles in the
LaunchBox index, retaining platform ownership and ambiguous IDs. An artwork alias
must not compete with a distinct exact canonical title: a sequel may declare its
predecessor's title as an alias. Prefer exact canonical names, then exact target
aliases, then provider alternate titles; retain genuine collisions and all IDs.
Keep donor-printing provenance separate from target-region ownership. An AUS code
under an EUR archive grouping remains Australian; unknown/custom donor regions
remain unknown rather than defaulting to Europe. Correct retained derivatives
through new immutable identities without rewriting their original receipts.
Carton-only reference fallback also checks LaunchBox `World` and unspecified
region art when a target-region face is unavailable. Preserve the original world
or unknown source region, use explicit composite provenance and retain the known
target region separately. This never permits foreign/unknown cartridge labels.
Inspect competing printings: a sharp console/accessory bundle front can belong
to the same title but cannot be fitted to a standard game carton. Use a reviewed
compatible source hash or retain the affected printing for review.
Carry an index-only audit into the actual collector with source/edition-bound
provider IDs, not another disconnected report. Use `prepare_catalogue_bindings.py`
and the packaging collector's `--catalogue-bindings` / `--binding-census` inputs;
retain manual decisions against exact source hashes and reviewed evidence.
Reject stale identities/indexes and foreign-platform IDs before acquisition.
Preserve nested catalogue namespaces (for example FDS inside NES) without changing
the library platform. Reuse the E: response cache and retain explicit unresolved
rows. Candidate IDs cannot overwrite conflicting raw-ROM metadata. Under the
existing reference-carton policy, empty edition regions need not discard bound
same-game carton faces: retain unknown edition regions, use `wor` for reference
art, and preserve actual source-region/composite provenance. This does not resolve
physical printing or permit unknown-region labels/manuals. Verify actual prepared
packs and normal delivery; mapping totals alone are not resource acceptance.
Fill a missing provider through the other provider's exact scoped canonical or
declared name only with a unique, retained anchor; preserve word-boundary and
numeric/operator collisions. Keep reviewed donor gallery faces when replacements
are absent. Reuse complete reviewed preparation via `--prepared-resources` and
its content/owner checks, retain NintAndBox panel inputs for remaining games, and
resume committed collection batches with `--resume` instead of duplicating work.
For reviewed binding corrections, use the actual collection's explicit
`--edition-id` subset and retain its full-census count/filter receipts; never
manufacture query rows/ranks or count a corrected subset as full coverage.
Existing owned raw-ROM matches can corroborate localized catalogue names after
checking the current provider ownership key, source fingerprint and actual
platform ID. Preserve separate source-media families and physical-printing gates.
Check actual artwork country names before declaring provider absence. Preserve
Australia/Canada and individual European/Asian country codes. A same-game regional
reference follows the target/English/world tiers, retaining its source region;
this cannot establish an English printing, target SKU or cartridge label.
Inspection-sheet captions must join actual packed edition IDs, since held or
previously reviewed report rows can be absent from a particular ZIP.
Before rebuilding another revision's carton, check complete reviewed same-game
resource sets against the scoped catalogue IDs. Require all shared provider IDs
to agree, keep target ownership and per-face source provenance (including explicit
unknown regions), and apply the existing reference/composite permission only.
Never carry a donor's labels, ratings or ROM facts across editions. Modified and
different-media sources retain their own gates; validate the prepared handoff and
normal publication/recovery before counting reused resources as coverage.
Same-game provider agreement alone cannot establish compatible packaging geometry.
For NES reuse, filter western NES versus Famicom carton/media families before
language or artwork preferences. Preserve unknown/export-family cases as explicit
holds. Inspect keyboard/accessory bundle fronts separately; do not fit them to a
standard cartridge carton. A staged candidate remains unaccepted, and a superseded
device staging copy must be retired through the exact cleanup workflow before it
can be mistaken for the final import cohort.
When a paused Windows crawl adds completed results after an earlier normal import,
verify that earlier preparation and its exact commit receipt before selecting a
delta with `prepare_desktop_crawl_import.py --edition-id`. Retain the full original
manifest/checkpoint, exact selected membership and selected/unselected provider
identity reviews. Do not clone a truncated census or restart an already committed
cohort to obtain fresh diagnostics. A retained raw response enriches its request
with the observed ROM identifier; verify that identifier against the archive
observation and container/source checksums rather than comparing it to the original
null field. Apply normal import, publication/recovery and acceptance to the delta.
An artwork alias is a candidate link, not proof of ROM revision, physical printing or modification
compatibility. Preserve a regional donor face when no English replacement exists
or replacement preparation fails; language preference must not destroy usable art.
The Cover Project is also registered as a potential artwork fallback; see the
pipeline reference for its custom-case/retail distinction and provenance limits.
It is not a NintAndBox-equivalent carton net or an already-implemented provider.
Before declaring a LaunchBox title absent, check No-Intro's relocated articles
and subtitles through the shared normalizer, retaining all words, platform scope
and ambiguous IDs. Valid public `.jpeg` artwork is supported alongside `.jpg`
and `.png`; do not let a filename filter terminate collection processing.
Evercade, Capcom Town, Toaplan Arcade Garage and Animal Crossing embedded sources do not establish original
NES/GBA cartridge printings. Keep their identities and any unproven physical
bindings separate, just as for Virtual Console and compilation rereleases.
Explicit `Possible Proto`, Sample, Kiosk, Test Program and limited reissue markers
also require separate physical bindings; uncertainty must not silently become a
confirmed original retail printing. A program revision alone is not a new mesh.
