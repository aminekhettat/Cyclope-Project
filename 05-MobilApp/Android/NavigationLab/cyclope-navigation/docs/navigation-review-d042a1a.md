# Cyclope GEN 3 pedestrian navigation review for Taoyu

Reviewed branch `CYCLOPE_GEN3_AndroidNavigation` at [d042a1a](https://github.com/aminekhettat/Cyclope-Project/commit/d042a1a2ca3c2a8e71616db5e83c9bc1824eceee). All source line references below refer to that revision. Paths are relative to the NavigationLab Gradle project unless stated otherwise.

Taoyu, the strongest part of your work is the translation of route geometry into decisions a pedestrian can act on. Combining two nearby turns and filtering crossings by route node are good examples. The next milestone is to demonstrate that a blind pedestrian hears the right instruction while there is still time to act.

**Assessment.** The navigation prototype has a well-tested core. The requirement to use TalkBack when enabled and Android text-to-speech (TTS) otherwise is partially met. Independent walking readiness remains unproven. This review proposes acceptance checks. It does not record field approval.

## Ownership and scope

- Taoyu introduced the positioning logger, address selection, routing, French instructions, simulation and route tracking in `9882a5f`. Subsequent work covers parsing and wording (`0c859d3`, `39ff718`), close manoeuvres and GPS recovery (`586bfe3`), Linux KVM and ATD emulator changes (`698b979`, `3bdff89`) and crossing announcements (`d042a1a`).
- The existing project structure, initial CI, additional tests and coverage gates came from other contributions. The shared VisionLab voicekit copy (`5a9b170`), host accessibility integration (`3514d72`) and subsequent checks are separate work. Coordinate shared policy changes with the voice maintainer. Navigation owns the relevance and expiry of its instructions.
- Evidence comes from source inspection, local static checks and [GitHub Actions run 49916592523](https://github.com/aminekhettat/Cyclope-Project/actions/runs/49916592523). No live routing request, local Android rebuild, physical phone audio test or accompanied walk was performed for this review.

## From an address to a walking instruction

Nominatim resolves a typed address. Short, long and double presses on simulated glasses controls cycle, select and reject candidates. Speech input is still a placeholder. OSRM uses the pedestrian endpoint `routing.openstreetmap.de/routed-foot` and `/route/v1/foot`, with full geometry, steps and node annotations (Osrm.kt, lines 28-36). This verifies client configuration. The server and local map accuracy were not independently tested. A walkable route can still have inaccessible entrances, stairs or difficult crossings.

Crossings.kt, lines 63-104, queries Overpass for crossing nodes inside the route bounds and filters them against OSRM node IDs. This helps exclude nearby unrelated crossings. Missing tags, unmatched nodes and repeated visits to a node can cause omissions. The order map keeps only the first visit. A mapped traffic signal gives no live signal phase. The request has a 30-second read timeout and currently delays route installation. On failure, guidance continues with an empty crossing list.

RouteFollower.kt, lines 32-57 and 149-255, projects positions onto the route. It prepares turns at 50 m, issues immediate instructions and arrival at 12 m, combines manoeuvres less than 20 m apart and announces mapped crossings within 20 m. Off-route detection requires three consecutive fixes beyond the larger of 25 m and reported accuracy. These are configuration values awaiting walking trials.

MainActivity.kt, lines 224-270, records GNSS, network, fused location, satellite status and step-based dead reckoning. Satellite status is diagnostic. Live guidance selects fused location when available on Android 12 or later, otherwise GNSS. The initial position may come from a different provider. The tracker does not automatically switch to dead reckoning when the selected stream stalls.

## Voice requirement traced end to end

1. RouteFollower produces an event. InstructionFormatter supplies French text. MainActivity.kt, lines 273-285, forwards the text and priority to the app adapter and NavigationVoiceBridge.
2. The bridge logs requested speech, buffers up to three distinct startup messages and waits for the shared TTS initialization callback, even for accessibility output. The host checks pending announcements every second after initialization.
3. In voicekit's AndroidVoiceOutput.kt, lines 16-48 and 78-122, the indicator is `accessibility.isEnabled && accessibility.isTouchExplorationEnabled`. This detects [touch exploration](https://developer.android.com/reference/android/view/accessibility/AccessibilityManager#isTouchExplorationEnabled()), not the identity or speaking state of TalkBack. Another service can satisfy the condition. A reader without touch exploration can coexist with app TTS.
4. Mute suppresses custom automatic guidance. With touch exploration, the app updates a polite live region through VoiceAccessibility.publishPolite. The accessibility service decides how to speak it. There is no confirmation of audible delivery. Otherwise the app uses French Android TTS when ready and advances on completion callbacks. Missing language data or speech failure can leave text as the only feedback.
5. Enabling touch exploration stops app speech. On the next offer or periodic check, a channel change clears pending speech. An interrupted or queued turn can disappear. Conversely, an event already sent to a reader cannot be recalled by stopping app TTS.

### Where an instruction can be lost

- **Timing.** Ordinary accessibility batches are separated by 10 seconds. At an illustrative 1.2 m/s, a pedestrian covers 12 m in that interval, the entire immediate-turn threshold. The reader may add delay. A one-second polling interval does not remove this gate.
- **Priority.** WARNING clears custom speech and resets the gate. INFO and INSTRUCTION otherwise share a FIFO queue. Crossings are INSTRUCTION. AnnouncementQueue.kt accepts three pending items, suppresses repeated keys for five seconds and retains recent keys across clear(). The caller ignores rejected offers. A warning can clear the queue and then itself be rejected as a recent duplicate.
- **Identity.** Keys use priority and wording. Two distinct turns with identical wording may collapse. Changing a distance can create two announcements for one manoeuvre. VoiceAccessibility.kt, lines 32-45, skips unchanged live text. A separate status region can also speak during guidance.
- **Replay and errors.** MainActivity.kt, lines 121-123 and 434-440, stores the last requested message before delivery. Replay only calls [announceForAccessibility](https://developer.android.com/reference/android/view/View#announceForAccessibility(java.lang.CharSequence)), deprecated at API 36 and potentially ignored. There is no direct TTS replay when the reader is off. Several network and location failures only update status or a toast. The last requested instruction can outlive a stopped trip.

## Recommended work and acceptance checks

### P0. Before independent walking trials

1. **Make guidance time-sensitive.** Give each event a trip ID, manoeuvre ID, deadline and priority. Replace stale distance updates and reserve capacity for warnings. Replay a relevant interrupted instruction once after a channel change. Test a full queue with two close turns, a crossing and a GPS warning. Record event creation, publication, actual speech onset and the moment each landmark is passed. Require zero missing critical cues, zero overlapping custom and reader voices and zero expired instructions. Agree a minimum reaction margin before field testing.
2. **Qualify both audio paths on physical phones.** Start with TalkBack on and off, switch both ways mid-sentence and while queued, then exercise mute, replay, identical consecutive turns, slow initialization, missing French voice and TTS errors. Include another accessibility service. Confirm the selected channel, exactly one audible relevant cue and correct replay in each supported mode. If neither channel is usable, provide a recognizable nonvisual failure signal and suspend guidance. Verify error feedback without a reader.
3. **Handle uncertain and missing positions.** At 40 m reported uncertainty the tracker warns and returns. At 30 m it resumes processing although recovery is announced only at 25 m or better (RouteFollower.kt, lines 154-167). A complete loss of fixes produces no update. Test 40, 30 and 25 m in sequence, a frozen provider, a GPS jump, opposite sidewalks and closely spaced entrances. Require a defined stale-fix timeout, audible degradation and no precise turn or arrival claim while confidence is inadequate.
4. **Invalidate stale requests.** MainActivity.kt, lines 288-385 and 422-430, allows late search, route or reroute callbacks to install obsolete state. Delay a response, stop the trip, then release it. Repeat with destinations A and B returned in reverse order. Require no restart after stop, only B active and no replay of A. When no initial fix exists, preserve the confirmed destination and test retry. The current long-press advice leads back to address entry once the selector has been cleared.
5. **Separate crossing proximity from permission to cross.** Test an unmapped crossing, a parallel street, a loop visiting the same node twice, an unavailable Overpass server and a crossing beside a turn. Require an explicit audible degraded mode, bounded route startup and one relevant cue per mapped encounter. Never infer permission to cross from map data. For example, say "Mapped crossing ahead, approximately 20 metres away."

### P1. Make the walking experience usable

- Compare reliable user heading with the first segment. Test a reversed start, different phone orientations and magnetic disturbance. Give relative directions only when confidence permits. Distinguish proximity to a building from finding its entrance.
- Provide accessible repeat and "Where am I?" commands using current progress. Test replay after walking 30 m and after cancellation. Complete French labels, errors and spoken input. Keep diagnostic logging separate from the primary walking controls.
- Define lock-screen, call and background behavior. MainActivity.onStop stops speech and normally stops recording positions, while logging and outstanding callbacks can continue. Test a call, screen lock and return to the app. Require predictable continuation or an explicit pause and a fresh instruction on resume.
- Complete the open-sky, building and walking trials in docs/01-positioning-study.md. Compare median and 95th-percentile position error, update intervals, outages and battery use. Document false turns, late cues and comprehension in controlled, accompanied trials with blind participants. Use consented, minimized location traces and define retention before collecting them.

### P2. Strengthen regression checks and documentation

- Cover the real Android adapters and app orchestration, then demonstrate at least 90% measured production coverage under the project standard. Report each scope separately. Make stable emulator checks blocking and reduce the existing lint backlog.
- Update the README's 25-test count and outstanding crossing item, the weekly log and the older emulator notes in docs/03-shared-voicekit-accessibility.md. Link each requirement to a test and evidence, including unverified field behavior.
- Make tools/verify_shared_voicekit.py portable across line endings and path separators. Verify an unchanged checkout on Windows and Linux and confirm that a genuine source edit still fails.

## Evidence and limits

Both CI jobs succeeded. Reports show 75 navigation, 37 voicekit and 20 app JVM tests plus 2 instrumented tests, **134 passed** with no failures or skipped cases. The emulator trial is non-blocking. SmokeInstrumentedTest checks package identity and activity launch with a view present. NavigationVoiceBridgeTest models routing with a Boolean. Five Robolectric activity tests examine accessibility wiring. None listens to physical TalkBack output.

JaCoCo figures below are covered counts divided by total counts from the reviewed run. Both measured scopes enforce 80% for each metric.

| Scope | Instructions | Lines | Branches | Methods |
| --- | ---: | ---: | ---: | ---: |
| Navigation | 6921/7114 (97.3%) | 709/715 (99.2%) | 604/639 (94.5%) | 233/263 (88.6%) |
| Voicekit core | 281/285 (98.6%) | 35/35 (100%) | 32/32 (100%) | 15/17 (88.2%) |

RouteFollower covers 107/107 lines and 81/86 branches. Voicekit coverage excludes its Android adapters. No equivalent app-wide JaCoCo result was available. Overall production coverage remains unverified. See navigation/build.gradle.kts, voicekit/build.gradle.kts and the repository workflow .github/workflows/android-navigation-ci.yml.

Android Lint reported 31 app warnings and none for voicekit. Navigation ktlint reported 296 main and 32 test findings in report-only mode. App ktlint excludes MainActivity and SmokeInstrumentedTest. The local static accessibility check passed for 13 labeled interactive targets of at least 48 dp, live regions and skip navigation. Physical focus and speech still require testing.

The Windows provenance script failed locally. All 12 committed voicekit files matched the recorded hashes. All 12 working copies matched after CRLF-to-LF normalization in memory, versus zero raw matches. Native path separators also affect dictionary keys. This isolates a portability issue without evidence of source drift in Git.

**Suggested first demonstration for Taoyu.** Reproduce the same close-turn scenario with TalkBack enabled and disabled, then change channels during a pending instruction. Bring a timestamped account of what was actually heard and where the pedestrian was at that moment. This will connect the strong algorithm tests to the user's experience.

## A practical guide for your next pull requests

Taoyu, start with one question. If the phone receives the right instruction, what evidence would convince you that the pedestrian heard it in time? Your existing simulator gives you a good way to investigate this without asking anyone to walk in traffic.

**How to read the evidence.** "Observed" means a check actually ran or a report was inspected. "Code" means the behavior follows from this revision's control flow. "Risk" means a plausible outcome to reproduce. "Feature" describes a proposed improvement. All listening scenarios below are proposed tests. No missed turn, duplicate speech or field incident is claimed as an observed event.

### First exercise. Trace one turn from creation to speech

1. Open RouteFollowerTest.kt and reuse a synthetic route with a turn. In a new test, emit a summary at time zero and an immediate turn at one second, 12 m before the junction. Use a fake monotonic clock. For this example use 1.2 m/s, so the turn is reached at 11 seconds. Do not use the demo's accelerated 6 m step as a normal walking speed.
2. In NavigationVoiceBridgeTest.kt, capture the event ID, creation time, queue decision and publication time. Exercise the real UpdateGate and AnnouncementQueue with the same clock. A Boolean routing stub alone misses the scheduling problem. Check times 1, 9 and 10 seconds. With no warning or reset, the current gate permits the second batch at 10 seconds. That leaves one second before the turn, even before reader latency.
3. On a stationary phone, replay the trace with TalkBack on, off and switched mid-message. Write down speech onset, completion and the words heard. Keep "unknown" when you cannot observe delivery. Compare this with the app log. Use synthetic locations and avoid recording private speech.
4. Submit the characterization test and a short explanation first. Agree a reaction margin with the team before changing timing. In the fix, assert that the actionable words are heard before the agreed deadline. Keep the old trace as the regression fixture.

### Suggested order of small PRs

Start with the exercise. Then take the numbered changes below in order, one independently testable behavior per PR. Split a section further when it crosses module ownership. You can work on items 2 and 3 while agreeing the shared voice contract. For each PR include a failing example, the new result, the affected module and any remaining phone checks. Keep implementation changes separate from this report.

### 1. Deliver the right cue before its deadline

**Code and risk.** A summary can delay a turn. Fill the three pending slots with ordinary messages, then offer a crossing. The fourth offer returns false and the caller ignores it. A pedestrian could hear an outdated distance instead of the crossing.

**Steps.** In RouteFollower and NavigationVoiceBridge, pass structured information until the last formatting step. Give a cue a trip, step, phase, urgency and expiry. Use remaining distance and confidence to update its deadline. In the shared queue, expose accepted, replaced, expired and rejected outcomes. Coalesce old progress updates and evict a lower-priority pending item first. Keep routine status pacing separate from time-sensitive guidance. Agree shared changes with the voice maintainer and synchronize both copies through the provenance process.

```text
if cue.trip != activeTrip or cue.stepAlreadyPassed: discard
else if cue.expired: request current guidance
else if pending contains cue.id: replace with current distance
else if full and a less urgent cue exists: replace that cue
else: enqueue or report an explicit rejection
```

**Regression.** Extend AnnouncementQueueTest and the exercise with all slots occupied, equal-priority ties, an expired turn and simultaneous crossing and GPS loss. Assert deterministic ordering, no stale turn and a recorded reason for every rejected cue. Verify actual speech timing separately.

### 2. Keep the current trip in control

**Code and risk.** In MainActivity.searchAddress, computeRoute and reroute, delay request A, press Stop or select B, then release A. Late callbacks can replace B, restart speech or report an old error because they write shared state without validating the request.

**Steps.** Extract a small session controller. Increment a generation on search, stop and destruction. Cancel previous work and give each route attempt a request ID. Validate both IDs on the main thread before updating results, errors, speech or the rerouting flag. Invalidate a pending recalculation when the old route is resumed. Apply the same guard to delayed crossing results.

**Regression.** Use controlled fake clients. Complete B before A, then repeat with A failing and with Stop before either reply. Assert only B can speak or set the destination, and Stop leaves no active follower, selector, pending replay or later announcement.

**Code.** Select an address before a location fix. MainActivity.handleSelection clears the selector, computeRoute asks for another long press, and onGlassesButton then focuses the address field. Save a waiting-for-fix state with the selected place. Offer an accessible retry and start exactly once on a fresh acceptable fix. Test long press, duplicate fixes, cancellation while waiting and a fix after cancellation.

### 3. Make location uncertainty audible

**Code.** Feed RouteFollower.update uncertainties of 40, 30 and 25 m near a turn. At 30 m the tracker still considers GPS weak but processes manoeuvres. Stop all samples and there is no update to announce the loss. A stale position can leave the user waiting silently.

**Steps.** Model reliable, degraded and unavailable states in the core. Separate the ability to estimate progress from permission to give an immediate instruction. Use a monotonic freshness timer outside onSample. Keep precise cues paused until recovery meets the agreed threshold. Validate source age and accuracy in bestPosition and onSample. Treat a provider listed as available but producing no samples as stale. Only switch to a fresh qualified source.

**Regression.** Add boundary cases at 35 and 25 m, oscillation, missing accuracy, a frozen fused provider with fresh GNSS, total loss and recovery. Expect one loss announcement per episode, no precise cue while unreliable, and a fresh instruction after recovery. Test three consecutive off-route fixes and an intervening valid fix separately.

**Risk.** Parallel sidewalks, hairpins or a GPS jump can project the pedestrian onto a later segment. Replay a synthetic loop with jitter and a backward walk. In Geo.kt and RouteFollower compare plausible progress against elapsed time, heading and recent fixes. Hold ambiguous matches for confirmation. Verify that a single jump cannot skip a crossing, trigger several obsolete turns or falsely announce arrival.

### 4. Handle speech transitions, repetition and failure

**Code and risk.** Toggle TalkBack during a turn. Enabling exploration calls stop and a route change also clears pending items. An interrupted cue may vanish. With another service providing touch exploration, the app may suppress TTS without a speaking reader. With a reader without exploration, speech may overlap.

**Steps.** In shared AndroidVoiceOutput and AnnouncementRouting, model channel, readiness and mute independently. Observe changes in both directions. Keep the current semantic instruction in the navigation host. On transition, cancel obsolete app speech, re-evaluate relevance and offer one updated instruction through the selected route. Never issue simultaneous fallback TTS merely because a reader provides no acknowledgement. Agree how users can explicitly select a usable channel when automatic detection is ambiguous.

**Regression.** Test reader on/off at startup, during playback and while queued, another accessibility service, rapid switching and mute across a transition. In fake tests assert a single selected output and no old-trip delivery. On a stationary phone check for gaps and overlap by listening, including while TalkBack reads a control.

**Code and risk.** Repeat a warning within five seconds. The bridge stops speech before the shared queue checks its retained key. This can silence the first warning and reject the second. Two identical turns can collapse. Two distances for one turn can both survive. Unchanged live-region text may produce no new event.

**Steps.** In NavigationVoiceBridge, AnnouncementQueue and VoiceAccessibility, decide whether to accept a replacement before interrupting. Scope duplicate suppression to event identity and trip. Clear obsolete history at trip boundaries. Distinguish successive turns using useful context such as street name or sequence. Route status and guidance through one arbitration policy while keeping diagnostic text available for manual reading.

**Regression.** Repeat the same warning at two seconds, two different left turns with identical text, a corrected distance and an identical first turn on a new trip. Expect one complete warning, both distinct manoeuvres, only the current distance and no competing status announcement. Check the actual live region on a phone.

**Code and risk.** Delay TTS initialization, reject French language data and simulate a speech error. The startup bridge waits for a TTS callback even when accessibility is available. The shared adapter can discard unready TTS messages or clear the queue on error. Search and route failures may only change text.

**Steps.** Decouple reader readiness from TTS startup in the app adapter. Add a bounded startup timeout and explicit unavailable state. Convert failures into localized, actionable status events. Route them through the usable channel, preserve the current instruction for retry and suspend precise guidance if neither channel works. Agree a distinct haptic failure pattern with users and provide an accessible recovery action.

**Regression.** Inject a missing callback, delayed success after Stop, unsupported French, failed speak callback and network errors with TalkBack off. Confirm reader startup does not wait for TTS, no silent continuation, no late replay and one actionable failure indication per event.

### 5. Keep crossing information accurate and timely

**Code and risk.** Replay a route visiting one crossing twice, a crossing outside the route and missing node annotations. Crossings.kt keeps only the first index. A repeated visit may go unannounced. Delay Overpass and observe that MainActivity waits to install the route. An empty result and unavailable data can sound identical.

**Steps.** Index returned crossing records by node ID, then iterate route occurrences in order. Retain the occurrence index and merge only duplicate observations of one encounter. Separate loading, available, missing annotations and failure. Start a bounded lookup tied to the trip generation. Offer a clearly announced degraded mode if data is unavailable. On late success, install only upcoming encounters. In InstructionFormatter describe mapped features without suggesting live traffic conditions.

**Regression.** Extend CrossingsTest with a loop, adjacent unrelated crossing, absent tags, crossing beside a turn, timeout and late response after rerouting. Require one cue per valid visit, no cue for an unrelated street, no retroactive cue, an audible availability state and no permission to cross.

### 6. Help the pedestrian orient, recover and arrive

**Feature.** At departure, a cardinal direction can leave the user unsure which way to face. In PositionRecorder and PdrFusion, expose heading age, reliability and device orientation. Compare a qualified walking heading with the first route bearing using the shortest signed angle. In InstructionFormatter offer a relative direction only when stable. Test 359 to 1 degrees, reversed start, phone in a pocket and disturbed compass. With uncertainty, ask for orientation confirmation instead of guessing.

**Code and risk.** Approaching within 12 m along the projected route can trigger arrival across the street. Separate approach, near mapped destination and confirmed arrival in RouteFollower. Check both lateral uncertainty and endpoint proximity. Request confirmation when the entrance is unknown. Test two nearby doors, opposite sidewalks and an offset destination pin. Never claim a specific entrance without evidence.

**Feature and code.** Press Repeat with TalkBack off, after walking 30 m and after Stop. The current button only requests an accessibility event and stores requested text. Replace this with a request for current follower state routed through the selected voice channel. Add a separate "Where am I?" action using confirmed street, remaining distance and next manoeuvre when available. Test both channels, mute policy, stale location and a stopped trip. Expect current information or an explicit unavailable response.

### 7. Make everyday controls usable away from the desk

**Feature.** In activity_main.xml and strings.xml, put destination, confirm, repeat, location, pause and stop first. Move positioning logs into a separate diagnostic section. Localize labels, errors and state changes in French. Connect SpeechInput through the host with an explicit microphone action, permission handling, cancellation and typed fallback. Reuse AddressSelector for spoken and typed results. Test ambiguous addresses, rejected permission, no match and cancellation. With TalkBack and large fonts, verify focus order and that no trip starts without confirmation.

**Code and risk.** Lock the phone, switch apps or take a call with logging on and off. MainActivity.onStop stops speech and conditionally stops recording, while callbacks may continue. Decide with the team when to pause. Implement one lifecycle owner for position, simulation and speech. On pause cancel callbacks and signal suspension. If continuous locked-screen navigation is required, design and validate a user-controlled foreground location service separately. On resume reacquire a fresh position and recompute the next cue. Test rotation, screen lock, calls and Stop during interruption. Require no unexpected background speech, duplicate subscriptions or stale cue on return.

### 8. Collect evidence and improve the build in separate changes

- **Positioning study.** In docs/01-positioning-study.md define reference points, phone placement, sample age and error units before collecting data. Use PositionRecorder and tools/analyze_positions.py on the same marked routes for each provider. Check the analysis on a small synthetic trace with known errors first. Report sample counts, median and 95th percentile error, missing intervals and battery use for each environment. Treat satellite status as diagnostics. Only choose a default after comparing results.
- **Privacy and field work.** A CSV export can disclose a route. Inspect a synthetic export through the share action. Minimize columns, restrict collection to explicit sessions, explain network destinations and agree retention and deletion before trials. Verify cancellation shares nothing and diagnostics contain no personal routes. After bench acceptance, plan supervised, consented sessions with blind participants. Record comprehension, late cues, false turns and interventions against the agreed criteria. Stop the trial on unsafe guidance.
- **Observed Windows failure.** Run tools/verify_shared_voicekit.py on a CRLF checkout. Raw hashes and native separators can produce a false mismatch. Define whether the contract covers Git blobs or working bytes. For a Git-blob contract use repository-relative POSIX keys and canonical tracked bytes, with a separate check for edited or extra files. Test Linux LF and Windows CRLF, a one-character Kotlin change and an extra file in disposable fixtures. Equivalent checkouts must pass and real edits must fail without rewriting the reference hashes.
- **Observed coverage gap.** Inspect the class lists in the Gradle reports. Add app and shared Android adapter coverage with matching build variants and test execution data. Exercise the real adapter with injectable engine and accessibility boundaries. Keep JVM and device results labeled. Verify a known untested class appears, missing execution data fails and the agreed production gate reaches at least 90%. Keep the listening protocol separate.
- **Observed CI limitations.** In the workflow, first assert expected test names and nonzero executed counts. Add a simulated search-to-replay scenario and an interrupted trip. Stabilize the emulator across repeated clean runs before removing continue-on-error. In an isolated test branch demonstrate that a failing assertion blocks the job. Triage lint findings by rule, fix small groups and tighten ktlint exclusions incrementally. Verify new violations fail without hiding existing warnings.
- **Observed documentation drift.** Compare README.md, docs/weekly-log.md and docs/03-shared-voicekit-accessibility.md against the reviewed workflow and results. Replace outdated counts with versioned evidence. For each requirement record the source, automated test, phone check, result and unresolved question. Ask a teammate to follow one entry from requirement to evidence and flag any claim they cannot reproduce.

You can bring the first trace to review even if the phone result differs from the prediction. That difference will help us decide whether to investigate the route event, queue, Android adapter or reader next.
