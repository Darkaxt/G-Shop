# Fork development contract

This fork is preparing two features: native Google Drive on-demand game storage,
and independent, freshly scraped metadata with rating overlays and integrated
metadata-backed filters.
An additional authorized S8 adds per-ROM companion launching: emulator/ROM on
the Thor's top display, linked installed Android app on the bottom. Review Cocoon
source/licensing when that stage starts, not during earlier-stage implementation.
Final S9 audits supported cartridge and legacy-media artwork coverage. It must
not open a second ACTIVE stage or trigger speculative console-art generation.
Authorized S10 adds emulator-aware save/save-state backup sync inside R-Shop.
Windows/PC compatibility runtimes (GameNative, WinNative and Starboard) are
outside S10's ROM-emulator save coverage; preserve their apps and data.
Leave the existing device save-sync app and laptop save-sync task unchanged until
S10 verifies their R-Shop replacement. Then identify and uninstall the exact old
device sync package and stop/disable only the scheduled task invoking
`sync-retrobat-saves.ps1`, as authorized on 2026-10-07. Preserve saves, cloud
backups and the laptop script. Do not start S10 while S7-S9 is ACTIVE.
Authorized S11 adds configurable managed ROM cache persistence/rotation to the
existing Settings panel, with unified or per-console scope. Reuse exact owned
removal and verified cloud recovery; preserve pins, the offline sample and saves.
This supersedes the former no-automatic-eviction restriction only within CACHE-01.
S11 remains NOT STARTED while S7 is ACTIVE; do not open a second implementation
front or silently enable deletion of pre-existing unmanaged files.

- Spec revisions 186-187 supersede the stage-serialization wording above ("second
  ACTIVE stage", "do not start S10/S11 while ... ACTIVE"): work proceeds as GitHub
  issues. The catalogue is client read-only (CATALOGUE-READONLY-01). Exception
  (revision 188, MODEL-CURATION-01): new 3D models are integrated one console at
  a time, and a missing or uncertain model pauses that console's model work for
  the owner's selection.
- Read `docs/SPECIFICATION.md` as the authority. Status and open work are only in the
  GitHub issues of Darkaxt/G-Shop. `docs/IMPLEMENTATION_PLAN.md` and
  `docs/IMPLEMENTATION_STATUS.md` are frozen history: search them for old evidence,
  never add status there.
- Before console, 3D model, carton or scene work, read
  `docs/agent-skills/gshop-console-integration/SKILL.md`.
- Implementation was authorized after preparation on 2026-09-08. Do not
  add routine approval gates. Standard metadata account credentials have been supplied;
  provider access must be verified, not inferred from credential presence.
- Preserve upstream behavior, licenses, and existing user data. Work on
  `codex/` branches. No forced pushes or unrelated refactoring.
- ROM Google Drive access is read-only. SAVE-01 separately authorizes opt-in
  backup-only writes in S10, never ROM/SD mirroring or archive mutation.
  Do not publish ROMs, private library inventories,
  OAuth tokens, account credentials, signing material, or diagnostic exports.
- Before artwork, pack import, publication or census work, read
  `docs/COVERAGE_WORKFLOW.md`.
- Old scraped metadata is not the baseline. Fresh scraping is required.
- Keep game identity, file identity, metadata provenance, transfer state, and
  installation ownership distinct. Never borrow a base game's score for a hack.
- No bulk downloads, library cleanup, account changes, device installation,
  release builds, or releases during preparation.
- During implementation, run one test workload at a time. Use bounded fixtures,
  deterministic events/cancellation, and streaming IO. Do not start another test
  process while the previous process is still running.
- Run Windows Gradle through the installed shared build-gate helper, holding
  `Local\Darka.AndroidGradleBuildGate` through inspection, waits and command exit.
  Follow QA-01's two-worker, no-parallel, 3 GB heap and native/test-fork profile;
  report observed settings and never interrupt another build to acquire the gate.
- Prefer `D:\Temp` for attributable temporary work; keep permanent source here.
  Remove only task-owned temporary artifacts after verification.
- Reconcile each implemented item against the specification and record fresh
  evidence in its GitHub issue. Do not call implementation complete with required deferrals or
  failed acceptance criteria. Commit verified work when applicable; deployment
  and release require their own authorization.
