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
