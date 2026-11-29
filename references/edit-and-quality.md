# Editorial workflow and acceptance

## Edit grammar
- Build a rough assembly without music first. The cause-effect story must read silently.
- Cut on action or gaze; maintain screen direction and eyelines. Cross the 180-degree line only with a neutral/re-establishing shot. Avoid jumpy scale changes unless intentional.
- Use inserts to compress time and hide generation discontinuities. Match object position, hand, action direction and lighting on both sides. J/L cuts (next audio before picture or previous audio after picture) can smooth scene changes.
- Hard cuts are default; use motivated whip/match cuts, fades or stylized transitions only where meaningful. No generic transition pack. Hold reveals; use silence or room tone before impact.
- Add music, room tone, Foley and sound effects in layers. Music supports arc rather than dictating every cut. Beat-sync selected cuts after a track is chosen and licensed. No claim that source music timing was measured.
- Grade across scene groups: normalize exposure, white balance and contrast, then creative look. Do not bury faces in black. Keep skin tones credible. Add optional grain consistently, not per-clip random artifacts.
- Add original title/end sting and subtitles in editor. For vertical keep text away from top/bottom UI and edges; preview in target app. Provide readable captions if speech exists.
- Output default: H.264 MP4, 1080x1920 (9:16) or 1920x1080 (16:9), 24 fps unless specified, AAC 48 kHz where audio is present. Use source-compatible frame-rate conversion and inspect artifacts; no artificial 4K claims. No clipping; suggested social master peak <= -1 dBTP, loudness roughly -14 to -16 LUFS when appropriate (not platform guarantees). Check with meters when available.

## QC scorecard (per shot, 0 fail / 1 repair / 2 pass, or UNREVIEWED)
Identity; costume/props; anatomy; temporal stability; location/lighting; action/readability; camera/framing; edit continuity; audio/rights (if applicable). Mandatory gates: identity, rights, gross anatomy, story readability and temporal coherence must pass; all applicable items reviewed before final acceptance. If unable to inspect an asset, mark UNREVIEWED and request user review. Do not invent QC scores. 
Check exact timeline durations, all required shots, no unexplained gaps/overlaps, available assets, actual trims, sync, spelling, safe crop, audio clipping, output file integrity. Rendered status is separate from approved.
## Failure recovery
Face drift -> reattach approved close face and full body, shorten clip, simplify head turns, use cutaway.
Costume drift -> explicit wardrobe state, cleaner reference, regenerate first frame.
Hands/props -> split action, use insert or off-screen implied event, keep grip state.
Unstable location -> use established background reference and fixed layout, avoid extreme camera moves.
Motion artifacts -> reduce choreography, render minimum supported length and trim clean frames.
Weak hook -> reorder opening only if story still reads; do not clickbait.
Pacing -> remove redundant establishing/reaction shots, preserve geography and payoff.
Unusable audio -> mute and rebuild cleared layers.
No assembly tool -> deliver CSV with asset IDs, source in/out, timeline in/out, transition, track and SFX; state final video not assembled. If local tools available and user has downloaded clips, assemble only actual files, verify duration and playback.
