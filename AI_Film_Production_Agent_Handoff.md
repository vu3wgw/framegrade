---
name: story-to-animated-film
description: Turn a story or reference clip into an edited animated film using character-first visual anchors, Blender previs, cost-routed Higgsfield image generation, FrameGrade 6, and Happy Wan reference-to-video.
---

# Story to animated film

Use this when Anji gives you a story, script, or a clip to recreate. Own the project from story breakdown to a checked, audible MP4. Approved visual masters define the finished style. Blender defines spatial layout, motion, timing and camera. Happy Wan brings them together. Use Higgsfield API for unattended orchestration where authorized, MCP for interactive generation, and browser only where required or materially cheaper under the agreed budget. Midjourney remains optional for look development or an existing locked style.

## Portable handoff — start here (V2.2, 16 December 2026)

This file is self-contained instructions for a new agent on a different account. No prior chat memory is required. It does not contain credentials or the original project assets. The receiving account must authorize its own tools, storage and spending. Treat the workflow below as the approved design; actual quality and time gains still require a controlled test.

### First message to the receiving agent

> Read this entire document and implement it as your production skill. First perform the read-only preflight, report which dependencies and assets are available, and create the project manifest. Use character-first group-frame staging, Blender motion guides, cheapest passing Higgsfield image models, the original FrameGrade 6 CLI and Happy Wan multimodal reference-to-video. Do not invent scores, spend without an approved budget, or use a different computer for restricted Blender work. Once inputs and budget are authorized, execute independent tasks in parallel and deliver verified local files rather than just prompts or provider links.

### End-to-end flow

```mermaid
flowchart TD
 A[Script and shot plan] --> B[Individual character masters]
 B --> C[Group frame candidates per scene]
 C --> D[Review and lock group frame]
 D --> E[Blender editable 3D scene and motion guide]
 E --> F[Extract useful Blender PNGs]
 F --> G[Generate appearance stills using cheapest eligible image model]
 D --> G
 B --> G
 G --> H[FrameGrade 6 CLI and independent continuity review]
 H -->|Fail| I[Fix specific issue or escalate model]
 I --> G
 H -->|Pass| J[Scene packet: 3D video + 2D stills + prompt + optional audio]
 E --> J
 J --> K[Happy Wan reference-to-video]
 K --> L[Full video and audio review]
 L -->|Fail| M[Repair smallest failing shot]
 M --> J
 L -->|Pass| N[Assemble and verify final MP4]
```

The same quality gate applies to new character and group masters before they are locked. Do not confuse the 3D guide (motion and composition) with the appearance references (identity and style).

### Connections and dependencies

| Component | Source / connection | Setup |
|---|---|---|
| Higgsfield MCP | https://higgsfield.ai/mcp ; https://mcp.higgsfield.ai/mcp | ChatGPT: enable official Higgsfield integration and authorize. Other MCP clients: add server URL and authorize via provider. Verify workspace and balance. |
| Higgsfield direct API | https://open.higgsfield.ai/quick-start ; https://open.higgsfield.ai/api-keys | Create an authorized key for the receiving account; store in a server-side secret or environment variable. |
| Higgsfield CLI | https://github.com/higgsfield-ai/cli | Optional local automation alternative; follow README, then `higgsfield auth login`. |
| FrameGrade 6 | https://github.com/vu3wgw/framegrade | Original project link recovered from previous skill. Repository was not accessible in public verification on 16 Dec; obtain authorized access or the original local checkout, inspect README, pin commit and run documented self-test. Do not substitute a new rubric. |
| Blender | https://www.blender.org/download/ ; https://github.com/blender/blender ; https://docs.blender.org/api/current/ | Install a stable version on authorized desktop; use built-in Python (`bpy`) for editable scene generation. Record version. |
| FFmpeg / FFprobe | https://ffmpeg.org/download.html ; https://github.com/FFmpeg/FFmpeg ; https://ffmpeg.org/documentation.html | Install a trusted build and verify tools on PATH. |
| Git | https://git-scm.com/downloads ; https://github.com/git/git | Optional for pinned dependency checkout and workflow versioning. |
| Midjourney | https://www.midjourney.com/ | Optional only for existing approved style or look development; not required for new pipeline. |
| FAL | https://fal.ai/ | Historical test route; not a required V2 dependency or automatic fallback. |

The FrameGrade repository is the only recovered project-specific GitHub URL. No Ashline/Lift source repository, original FrameGrade weights, exact CLI invocation or private asset URLs were recovered. Request the original files/access if needed; do not fabricate them. The other repositories are dependency references, not claims that we used their source checkouts Monday.

### Fresh-account connection preflight

1. Verify approved project directory, computer hostname and available disk space. For the original Anji project use the home desktop only for Blender, never laptop ANJI. For a different owner confirm an equivalent authorized machine; do not assume access to Anji's PC.
2. Verify Blender version, FFmpeg/FFprobe versions and Python environment; use Blender's bundled Python for `bpy`. Keep dependencies isolated; do not remove existing software to install this workflow.
3. Connect Higgsfield, verify selected workspace, balance and current models. Discover exact tool schemas from the receiving client. A connected account is not spending authorization.
4. Retrieve the original FrameGrade checkout and verify its documented self-test. Record commit/build and scoring coverage. If inaccessible, mark quality gate blocked and prepare local assets only.
5. Check input assets and ownership: script/source, character references, approved style, existing `.blend` files, guides and prior shot table. Record missing inputs. Verify upload/download path with a permitted test asset; never claim a local path is a cloud media ID.
6. Confirm deliverable length, resolution, FPS, cost ceiling and maximum attempts. No paid generation until authorized.

For an agent running on Windows with Node already available, the optional official CLI installation is `npm install -g @higgsfield/cli`. Prefer a pinned release for reproducibility. Read-only setup commands include `higgsfield version`, `higgsfield model list`, and `higgsfield model get happy_wan`; inspect `higgsfield account --help`, `higgsfield workspace --help`, `higgsfield upload --help`, and `higgsfield generate --help` for current flags. Use the official README instead of assuming parameters. Do not run sample paid commands merely to test authentication.

Direct REST uses base `https://api.higgsfield.ai`, model-specific paths and header `Authorization: Key <complete-key>`. The official quick-start uses server-only `HF_API_KEY`. Keep the full copied credential intact. Submit JSON to the documented model path; persist request ID and returned status/result URLs; poll according to the live docs, download originals and verify. Never embed a key in this file or a browser bundle. MCP, CLI and direct API may have different billing; verify the actual account and route. Source: https://open.higgsfield.ai/quick-start and https://higgsfield.ai/enterprise-help-center/platform/integrations (verified 16 Dec 2026).

### Suggested local project layout (new convention, not a claim about existing files)

```text
Project/
  inputs/                 # original script/video and authorized references
  plan/                   # beats, shot table, cut map
  masters/characters/
  masters/groups/
  blender/                # editable .blend and generation scripts
  guides/                 # scene MP4s and native PNGs
  stills/approved/
  stills/rejected/
  video/raw/
  video/approved/
  qa/                     # FrameGrade output and continuity reports
  manifests/              # jobs.jsonl, asset index, benchmark.csv
  delivery/               # master MP4 and notes
```

Example manifest record (illustrative, not a submitted job):

```json
{"scene":"S01","shot":"S01_SH01","stage":"still","model":"seedream_5_0_flash","reference_hashes":[],"prompt":"<approved prompt>","job_key":"<sha256>","request_id":null,"status":"planned","quoted_credits":null,"actual_credits":null,"framegrade_build":null,"framegrade_score":null,"coverage":null,"continuity_pass":null,"output_path":null,"started_at":null,"completed_at":null}
```

Use states `planned`, `quoted`, `submitted`, `running`, `downloaded`, `review_failed`, `approved`, `blocked`. Write state atomically and reconcile jobs on restart. Keep secrets and expiring signed URLs out of portable logs. Record reference ordering and roles, settings and model version in every job.

### Historical context and non-negotiable decisions

- Monday 14 December: Ashline experiment used Blender-first previs, Midjourney references and multiple video model tests. The six-shot test target was 10.00 seconds, 1280×720, 24 fps (240 frames), editable scene plus PNG keyframes and MP4. Project directory originally `Documents\Ashline`. The historical test did not establish a trustworthy cost or wall-time baseline.
- The new design starts with character masters and one selected group frame per staging setup, then creates detailed Blender scenes, then finished 2D stills from Blender PNGs. This should reduce staging rework and browser overhead, but is not yet benchmark-proven.
- For every required production still use original FrameGrade 6 with a 90/100 minimum, plus separate continuity checks. The exact six dimensions and weights were not recovered; use the real implementation rather than rewriting it.
- Happy Wan standard is the default final video model. Do not switch to Prime, MiniMax or another paid model without authorization.
- Reuse assets, parallelize independent work, and repair only failures. User wants the workflow executed with minimal routine approval requests, within authorized limits.

## 1. Lock the story before touching a generator

Write a one-line premise, then map setup, escalation, reveal, and payoff. For each beat, record what the audience learns, who says or does it, and what must remain true in the next shot. Mark essential lines, reaction holds, prop handoffs, and reveal shots as **must keep**. When a source clip exists, review picture and audio and align this map to source timestamps. Treat it as the reference for story, not just camera movement.

Choose runtime, aspect ratio, delivery format, and scene breaks. If a provider caps length, split at a real beat or show a distinctly labeled shorter test. Do not delete a setup line and keep its punchline. Do not speed up the whole reference to fit a quota.

**Output:** a story-beat list and a shot table, with one row per cut or continuous shot.

| Shot | Beat, line, or reveal | In–out frames | Camera and screen direction | Cast + action | Prop/state at cut | Must-keep cue |
|---|---|---|---|---|---|---|
| A07 | Reveal what is in the bag | At native FPS | Near-overhead; bag fills frame | Only a sleeve and hand | Soft handled bag opens; white console and separate game case visible | Hold long enough to identify both |

## 2. Lock characters and one master group frame per scene before Blender

Reuse existing approved character masters whenever possible. Otherwise generate individual character references, including readable face, full-body silhouette, wardrobe, and front/three-quarter views as needed. Record identity IDs, relative heights, proportions, palette, and fixed style. Use existing approved style references (including Midjourney outputs) rather than reinventing the look.

Generate a small set of group-frame candidates using all relevant character references and scene requirements. Pick one approved group frame per scene or genuinely distinct staging setup; use it to establish scale, actor positions, composition, environment and lighting. Check every new production image using section 5, including character masters, group frames and required shot references. Do not rebuild Blender to reproduce incidental errors in a 2D image: reconcile the group frame with the story and continuity first. Reuse group frames for unchanged setups. For action-heavy scenes where staging remains uncertain, start with a rough blockout in parallel and lock the group frame before detailed previs.

**Output:** locked identity/style references, approved group frames, scene layout notes, and reference manifest.

## 3. Build the editable Blender animatic from approved group frames

Run true 3D work on the approved home desktop when that restriction applies. For Ashline and subsequent desktop-only jobs, use the approved home desktop, never the HP laptop ANJI. Use the group frame to anchor relative heights, stage positions and set layout; keep reusable rigs, simplified sets, one camera per shot, and an editable scene. Use fast viewport/preview rendering unless finish is needed to communicate motion. Put effort into grounded feet, hips and weight shifts, hand contact, clear silhouettes, eyelines, and reactions, not photoreal props.

Review the continuous guide, especially entries, exits, prop handoffs, and the frames on both sides of each cut. For complicated actions, inspect every 10th frame and inspect contact frames more closely. Fix the guide before paying to animate it. Export exact-duration motion guides with frame count, FPS, and a matching cut map.

**Output:** editable scene, per-scene guide MP4s, and a locked cut map.

## 4. Generate finished shot stills from actual Blender frames: cheapest passing model

Extract native PNGs from the approved Blender guide: a base framing still for each location or camera family, plus critical inserts, reverses, reveals and prop contacts. Pick useful frames rather than blindly taking the first frame. Use the Blender PNG for composition, the approved group frame for look and spatial relationships, and character masters for identity. Name the purpose of each reference in the prompt. Only generate distinct, useful stills; reuse approved assets where appropriate. Keep reference roles separate when supported. Reject flipped screen direction, actor swaps, lost or duplicated props and inconsistent geography.

Route image generation by input requirements and measured cost per accepted image, not by brand or unit price alone. Fetch the live catalog, model schemas, quote, account balance and concurrency before submission. Initial candidates to benchmark (API list prices checked 2026-12-16; not guaranteed, and not MCP credit quotes):

| Candidate | Reference capability | Initial use | Price |
|---|---|---|---|
| Soul 2 image-to-image | One image, optional trained Soul ID | Single-character or simple reference-based shot; only if style/identity passes | $0.0032–0.0057/image |
| Seedream 5.0 Pro edit | 1–10 separate images | Multi-character, Blender + identity + style, group frames | $0.054 at 1K/1.5K; $0.108 at 2K |
| Other current reference-capable image editors | Verify exact schema, price and quality | Escalate only if cheaper eligible routes fail | Live quote |

### Connected Higgsfield MCP catalog and quote baseline (2026-12-16)

MCP connection verified. These are price-only quotes for one 16:9 image at model defaults, without uploaded references; re-quote actual inputs before generation. Credit quotes are not API dollar prices. Exact and rounded credit fields can differ; verify billing from actual receipts.

| Model ID | Exact quoted credits | Reference support | Default/notes |
|---|---:|---|---|
| `soul_2` | 0.12 | 1 image | 2k; whole-credit field 1; style_id cannot be combined with image reference |
| `seedream_5_0_flash` | 0.50 | Up to 10 images | 2k default, 1k/1.5k also supported; first multi-reference benchmark candidate |
| `seedream_v5_lite` | 1.00 | Multiple | basic quality default |
| `nano_banana_2_lite` | 1.00 | Multiple | 1k; mask support |
| `gpt_image_2_6` | 1.00 | Up to 16 images | 1k, medium default |
| `nano_banana_2` | 1.50 | Multiple | Re-quote settings |
| `seedream_5_5` | 1.50 | Up to 10 images | Re-quote settings |
| `seedream_v5_pro` | 2.50 | Up to 10 images | Re-quote settings |

Among quoted candidates, benchmark Soul for simple single-reference stills, Flash for multi-reference scene stills, and the 1-credit models as alternatives; escalate based on measured acceptance, not an assumed quality hierarchy. Refresh the catalog before each project; these are not an exhaustive cheapest-model search. Use explicit model IDs for the selected benchmark or production route where supported. Pass image use_case `characters` for character masters or `film_story` for scene stills. Quotes do not establish quality or generation readiness.

These candidates are not proven winners. On a representative set, compare matched inputs and resolution, FrameGrade score/coverage, identity and composition pass, elapsed time, attempts and actual billed cost. Choose the cheapest reliable model per shot class; avoid a single-image model when distinct references are necessary. Do not compress separate references into a collage unless tested and appropriate. Default to one initial generation plus one targeted correction at a failing tier before escalating; stop at the budget/attempt cap. Do not force a low-cost model to repeat indefinitely. Prefer 1K/1.5K only when adequate for target output and the quality gate. Never upscale merely to game the grade.

**Output:** approved shot/base/detail stills, per-image provenance (model, reference hashes, prompt, request ID, cost, score, pass/fail), and rejected variants recorded without regenerating passing images.

## 5. Run two separate checks on stills (reviewer / fixer loop)

Run the actual [FrameGrade 6](https://github.com/vu3wgw/framegrade) CLI on original generated files. Verify its self-test and report the build, per-file score and coverage. Use the agreed threshold on each required base still (90 by default unless Anji explicitly changes it for that job). Reviewer agent runs the actual CLI and independent continuity review, reporting specific failures. Fixer agent changes only the failing image, prompt, references or model, then sends the native result back to the reviewer. A failed required image cannot proceed to paid video. If a required still falls short, improve visible framing, lighting, clarity or action and try a targeted variant. Stop blind rerolls when improvement stalls. Do not average away a failed base still, change files merely to game the score, or substitute a made-up score if the tool is unavailable.

Independently compare faces across the chosen views and compare each still with its Blender composition. A high still-quality score does not prove face consistency, camera accuracy, or narrative clarity. A focused insert can be useful without being a base image, but only relax a required score gate with the user's authorization.

## 6. Send scene packets to Happy Wan (Higgsfield)

For each scene, send its own Blender guide as the timing and motion input. Attach the relevant approved base stills and detail inserts as appearance inputs, and the same locked character anchors as identity inputs. Name each reference by role in the prompt. Include exact cuts or camera moves, required dialogue with speaker and timing, room tone and effects, and the continuity constraints at the seam. Keep clip-to-clip camera, wardrobe, prop state, and voice anchored to the same masters; for a continuous cut, use the previous last frame as an additional reference if supported.

Default to Happy Wan Reference-to-Video (`alibaba/happy-wan/reference-to-video`, mode `omni_reference`), not start/end-frame-only mode. Pass `video_urls` for Blender motion guides, `image_urls` for approved appearance and identity anchors, optional `audio_urls`, `prompt`, explicit `duration`, `resolution`, `aspect_ratio`, and `generate_audio`. As documented 2026-12-16: 2–45 whole seconds output, up to 50 images, 10 videos (45 seconds combined input video maximum), 10 audio clips. Use only the relevant references; for fractional cuts generate the required whole-second duration and trim carefully without losing beats. Use secure fetchable media URLs with sufficient expiry. Verify real endpoint behavior and use only authorized uploads.

### Happy Wan through connected MCP

Live model ID: `happy_wan` (standard; Prime is separate and not the default). Use `mode: generate`, `duration`, `resolution`, `aspect_ratio`, `generate_audio: true` and canonical `medias` entries with roles `video` (approved Blender guide), `image` (approved stills and character anchors), and optionally `audio`. The connector maps these to model-specific reference roles. **Do not use `start_image` or `end_image` together with reference media.** A previous clip's last frame may be a generic image reference, not a guaranteed exact first frame. Catalog limits: output 2–45 whole seconds, up to 50 images, up to 10 videos totaling 45 seconds, up to 10 audio references of 2–45 seconds each. Use 16:9 and 720p for the Ashline benchmark.

Live price-only MCP quotes (no guide or stills attached, 720p, native audio enabled): 5s=10 credits; 10s=20; 15s=30; 30s=60; 45s=90. These are NOT complete scene packet quotes; the effect of reference video length on MCP billing is unverified. Re-quote with confirmed media and verify no adjustments remove necessary settings. Do not confuse with direct API billing. No generation was submitted for these checks.

API price is (measured input video seconds + requested output seconds) × rate: $0.05/s at 480p, $0.10/s at 720p, $0.20/s at 1080p. A 10s guide + 10s output costs $1/$2/$4 respectively, before discounts and retries. Images/audio references do not add video seconds. Do not assume a 45s guide plus 45s output costs only 45s. Choose final resolution according to delivery requirements; use a short 480p pilot for new risky setups only if authorized and likely to reduce total cost, not a mandatory duplicate render for every shot. Start with 5–15s coherent beats for difficult action or dialogue and extend to longer coherent sequences after validation; do not split arbitrarily or promise exact motion reproduction.

Check the live model can take the guide and stills together at the intended length and with audio, then verify the actual quote. Respect the agreed budget and number of attempts. Free-only means no paid fallback. Ask once, early, if a login, mandatory upload approval, unsupported duration, or spending decision prevents continuing. Verify transfers before relying on them; give one precise action if a handoff cannot be avoided. Do not grow the queue by resubmitting uncertain jobs. Record job IDs, cost, and state so a retry or restart resumes from the last verified step.

## 7. Automate, cache and parallelize without losing control

Use an authenticated Higgsfield API client on the approved orchestrator for bulk jobs: upload assets once, cache by content hash, submit, persist request ID immediately, poll existing status, download original output, verify and record. Keep keys in environment variables/secret storage, never in the skill or logs. MCP is an alternative for conversational generation and account/asset lookup; its device-file upload may require user interaction, and automated generations consume credits even when website unlimited/free offers exist. Check current quotes for MCP vs API vs authorized browser promotions; do not equate them. Do not fall back to browser or FAL paid generation without authorization when a job is restricted. If no authenticated route or budget is available, stop at verified local artifacts and report the single blocker.

MCP implementation: look up model constraints using `models_get`; preflight with `estimate_image_cost`/`estimate_video_cost` and reuse the quote reference where applicable. Reuse confirmed media IDs or completed job IDs. Upload attached files through the attachment helper; do not pretend a desktop-local path is an uploaded media ID. Batch independent images/videos in groups of up to six, track each index and job ID, and wait in groups of up to eight, with at most 15 seconds per wait call. Download original completed outputs for real FrameGrade/continuity checks. On uncertain submission, reconcile IDs before retrying. Respect current destination preferences and never silently switch paid/free balances. No paid production or benchmark without authorized budget; connection alone does not grant spending approval.

Maintain a durable manifest per project with job key (hash of model/settings/prompt/input hashes), request ID, status, file paths, start/end timestamps, cost, quality scores and review notes. On restart, reconcile existing jobs instead of resubmitting. Keep images, guides and editable files on the approved project drive; do not delete originals. Parallelize independent character masters, scenes after anchors lock, and shot stills after guides lock, within the live concurrency and budget. Run FrameGrade and continuity review as soon as each image arrives; queue only approved scene packets. Do not let one failed shot block independent approved shots. Track wall time separately from model queue/render time and manual interaction time.

### Regression benchmark against the December 14 Ashline approach

Use the existing six-shot 10.00s, 1280×720, 24fps Ashline scene on the approved desktop. A = documented Blender-first/Midjourney-reference workflow. B = character/group-first, API/MCP, cost-routed stills, same Happy Wan model/settings for both arms in a controlled new test. Use identical story beats, shot requirements, quality gates, budget and final resolution. Reuse assets symmetrically or measure cold and warm runs separately. Compare manual minutes, elapsed time, Blender rework, first-pass and final still acceptance, cost per accepted still, video attempts, cost per accepted second, continuity and must-keep cue pass. Record failed and stalled runs; don't invent Monday's missing timings or treat a browser timeout as measured speedup. A separate end-to-end comparison may include original provider differences but cannot isolate the cause. Adopt B as provisional default, not as a demonstrated improvement until matched tests pass. No paid benchmark without an authorized budget.

### Provider reference documentation

- https://higgsfield.ai/mcp
- https://higgsfield.ai/creator-hub/help-center/integrations/how-do-i-connect-higgsfield-to-ai-agent
- https://open.higgsfield.ai/explore/image
- https://open.higgsfield.ai/models/higgsfield-ai/soul/v2/image-to-image/api-reference
- https://open.higgsfield.ai/models/bytedance/seedream/v5.0/pro/edit/api-reference
- https://open.higgsfield.ai/models/alibaba/happy-wan/reference-to-video/api-reference
- https://open.higgsfield.ai/pricing

## 8. Review and deliver without a routine approval loop

Watch full scenes, hear or transcribe the actual audio, then compare in order with the story-beat list and the source edit. Check every must-keep cue, who speaks, whether the reversal makes sense, eyelines, character identity, prop continuity across cuts, and whether the same space holds together. Inspect the native downloaded media, not just the provider's completion badge. Repair the smallest failing shot or audio beat within the authorized budget; keep passing work. A technically valid file that loses a necessary beat is a test, not the final film.

Deliver the joined MP4 with verified duration, frame size, FPS, and audio. Include individual clips, editable Blender source, keyframes, and a concise notes/manifest file when useful. Call out any intentional departure from the reference. Do not present previews, temporary provider links, or placeholders as a finished master.

## Lift: the regression example

- Preserve the delivery-person misunderstanding, elevator banter, “I live here,” doorway reversal “I actually don't have a boyfriend,” and the couch payoff. The short render kept the two boyfriend lines but cut the social setup that made the original exchange funny.
- Extract the elevator trio, overhead console and game-case insert, doorway punchline, and both controller angles from the Blender guide. Use each still for the correct role. In the test, the controller appeared on the sofa back in one angle and in the man's hands in the next. Specify one controller and its state before and after the cut.
- Match story first, timing and continuity second, appearance third. A first test can intentionally be shorter; do not claim it recreates the full source.

## Appendix A — Practical local verification examples

Use actual paths on the approved machine. These are generic command examples, not verified local installation paths or completed commands.

```powershell
hostname
blender --version
ffmpeg -version
ffprobe -version
# Run an agent-authored Blender scene build script only after reviewing it.
blender -b --python build_scene.py
# Inspect actual delivered video metadata and streams.
ffprobe -v error -show_streams -show_format -of json delivery/master.mp4
# Extract a native reference at a selected timestamp.
ffmpeg -i guides/S01.mp4 -ss 00:00:02.000 -frames:v 1 guides/S01_ref.png
```

At 24 fps, validate decoded frame count as well as declared frame rate and duration. Verify audio stream exists and listen to dialogue; a stream alone does not prove usable audio. Keep originals and use separate output filenames.

## Appendix B — Scene packet prompt template

```text
Scene ID: <id>; output <whole seconds>, <aspect>, <resolution>.
VIDEO REFERENCE 1: Blender guide — match staging, actor motion, camera path, cuts and timing.
IMAGE REFERENCES: enumerate in the actual uploaded order, identifying group composition, character identity and required inserts separately.
STYLE: preserve approved visual look, lighting, palette and clothing.
ACTION / CAMERA: list beats and timing; preserve screen direction, eyelines and prop states.
AUDIO: speaker names, exact dialogue and timing, room tone and required effects.
CONTINUITY: state at entry and exit, one instance of each required prop, no identity swaps.
MUST KEEP: enumerate required story cues.
```

Map reference roles to the live provider schema; this template is prose, not an API request. A previous final frame used as an ordinary reference is not a guaranteed exact first frame.

## Appendix C — Handoff checklist

- [ ] Receiving account connected and authorized; balance and complete-packet quote checked.
- [ ] Original FrameGrade code and self-test verified; no fabricated grades.
- [ ] Approved desktop and project storage available.
- [ ] Script, source media, character/style masters and any existing editable scenes supplied.
- [ ] Budget, attempts, deliverables and ownership confirmed.
- [ ] Master group frame and Blender guide approved by automated/agent QA.
- [ ] Required stills each pass both checks.
- [ ] Happy Wan packet submitted only after gates pass; IDs persisted.
- [ ] Native output checked for story, motion, visual continuity and audio.
- [ ] Final MP4 and editable sources delivered, costs and blockers recorded.

No credentials, binaries, original source assets or installed agents are bundled in this Markdown. It is an execution specification, not a preinstalled working application.