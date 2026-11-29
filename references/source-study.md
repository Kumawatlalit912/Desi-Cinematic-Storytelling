# Source study | 2026-11-29

## Scope and method
User-supplied `batmanEditingSkills.zip`: 15 MP4s, 40,375 decoded video frames, 1,625.87 seconds, 14 landscape (1276x720) and one portrait (480x854), 24/25/30 fps. Original filenames and per-video notes are in `shot-statistics.csv`. The collection includes related material outside the main Batman narrative; attribution of each file was not independently authenticated.
Every decoded frame was scaled to 96x54 RGB for automated visual-change analysis. Adjacent-frame mean absolute RGB difference plus 35 times normalized 8x8x8 RGB-histogram L1 distance provided a cut score. Candidate local peaks required score >= max(23, 2.6 times a local median over up to 25 score samples), and pixel difference >=15 or histogram distance >0.24. Peaks within 0.22s were merged, retaining the higher score. Initial/final edges were used to compute estimated segment lengths. The method may miss subtle cuts, dissolves or quiet reverse angles and falsely flag motion, effects and flashes; it is not a manually verified edit decision list.
915 candidate boundaries, 930 estimated segments including edges; pooled median estimated segment duration 1.42s. 13/15 videos have an estimated per-video median between 0.9 and 2.0s inclusive. Short VFX video and slower night episode are outliers.
Visual review: 2-second systematic samples stored; approximately 12 uniformly distributed selections per video visually inspected in contact sheets (short clips repeat some samples). This is a manual sampled review, not a human review of every frame or candidate cut. No audio audition, beat detection, dialogue transcription, lens metadata, production prompts, creator project files, or original generation model logs were available/verified. Do not claim exact camera lenses, sound timing or creator workflow.

## Observations by file
- V01: Short standalone VFX vehicle/hover action in dusty landscape; not a representative narrative episode.
- V02: Comment-card opening; masked hero in village lanes and fields; vehicle/travel and domestic cutaways; red graphic finale.
- V03: Older hero introduced through ordinary work, walking, bicycle, drink and facial/costume inserts; warm dusty daytime; blue title.
- V04: Title card; antagonistic confrontation, masked face details, indoor practical light, household objects; red finale.
- V05: Night fair lights, child reaction, antagonist face/lips, dark hero confrontation, human reaction and black end card.
- V06: Indoor confrontation with recurring faces, household setting, child/parent reaction, practical window light.
- V07: Night fair/road setting, eye close-up, local vehicles, two costumed heroes, confrontation and masked reaction.
- V08: Older hero at market; wide street/field geography, emotional close-ups, dust and daylight, night shift.
- V09: Masked hero/antagonist, memory-like inserts, child/older hero reactions, night fire and red eye effect.
- V10: Railway/location title, poster, bicycle and rural road, costume preparation, unusual local transport, confrontation.
- V11: Comment-card opening, crime-show-like scenes, office and road/night imagery, aerial group composition, CID-like ending.
- V12: Wedding footwear/ritual inserts, crowd and warm string lights, costumed hero, red stylized end sequence.
- V13: Title, masked hero, hands/phone, paper boats, fruit/animal inserts, younger character and emotional contrast, red ending.
- V14: Title overlay, market chaos, low inserts, rural action and wet road, masked hero, stylized red conclusion.
- V15: Title, night fire, hand/face/prop and vehicle inserts, domestic/emotional imagery, fire-lit hero and effects-heavy escalation.

## Public context
Public coverage identifies Sujal Jaiswar and describes the localized superhero premise, Indian music, cinematic editing and a mixture of AI-assisted and filmmaking techniques. It does not establish the actual model, prompt, exact camera equipment or pipeline for every uploaded file.
- https://www.moneycontrol.com/technology/sajan-sajan-desi-batman-trend-how-to-make-the-viral-reel-for-instagram-and-youtube-shorts-article-14087219.html
- https://www.oneindia.com/india/meet-sujal-jaiswar-the-creator-bringing-batman-to-indias-streets-with-his-desi-batman-videos-8264959.html
- https://www.socialketchup.in/viral-indians/sujal-jaiswar-desi-batman-12838200

## Generalization
Use the transferable shot grammar, contrast, pacing, continuity and emotional storytelling rather than the original costume, identities, recurring protected characters, soundtrack or scene sequence. The source videos and frames are deliberately excluded from the redistributable skill. Recommendations elsewhere are proposed techniques, not claims that the creator used those settings.
