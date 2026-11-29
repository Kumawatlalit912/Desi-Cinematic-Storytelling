# Prompt recipes

Replace all placeholders before generation. Use actual media reference roles as supported by live connector. Describe what the model should render, not editor-only instructions. A separate shot prompt is better than a huge screenplay passed to one call.

## Character identity still
Photorealistic cinematic casting reference of [original character ID], [adult age, build, stable hair/face/skin descriptors, distinguishing features], wearing [exact wardrobe materials, colors, fit, footwear, accessories]. [front / profile / three-quarter / full body] view, neutral expression, neutral seamless background, soft even light, natural skin texture, realistic anatomy, no text, no logos, no other person. Identity and proportions unchanged from approved [asset ID] where available.
Generate each view separately using the same approved anchor, then expressions (neutral, concern, restrained smile, resolve) and costume variants explicitly. Do not ask a video model to infer identity from names alone.

## Location still
[Location ID], [region/architecture], [time/weather], [layout and fixed landmark positions], [practical light direction], [foreground/midground/background], documentary-real texture, [lens equivalent], [shot angle], no unrelated subjects, no legible random text. Reverse view must retain geometry. Use approved reference IDs.

## Shot keyframe still
[shot ID] [size and angle], [identity references + costume state], [location references + props], [exact screen positions, pose, hands, eyeline], [expression], [moment just before action], [lens/framing and depth], [light source and palette], realistic texture, [composition for output aspect]. Maintain approved features and costume, no unrequested additions. Add titles in editing.

## Single-shot video
Use [approved identity reference IDs for identity], [location ID for layout], [start keyframe ID for starting composition], [optional end keyframe ID for ending pose], [optional authorized motion reference]. 
One continuous [supported duration] shot. [Subject] starts [pose, screen position, gaze]. At [relative beat] [single action with physical cause]; ends [exact pose, screen position, gaze, prop state]. Camera [single movement, speed, angle, lens equivalent]; foreground and background [specific secondary movement]. Expression [subtle progression]. Lighting [source, direction, continuity]. Natural inertia, stable anatomy, consistent face, same costume materials, same location. No spontaneous text, no logo changes, no cut within shot, no added people. Audio [off/ambient only/dialogue exactly as requested]. 
Negative constraints are prompt text unless the live schema supports a separate negative field. No unneeded camera jargon.

## Controlled multi-shot (only supported mode)
Duration [X]. 0–A: [composition/action]. A–B: hard cut to [new angle and one action]. B–X: [reaction/payoff]. Same identity/location refs, match screen direction, consistent lighting/costume. No extra transitions or shots. Internal timestamps are guidance, not guaranteed; inspect and trim. If timing/identity fails, split into individual clips.

## Emotional insert
Extreme close-up of [eyes/hand/prop], [micro-motion: fingers tighten, breath, focus shift], shallow but plausible depth, natural light, fixed identity and geography. Hold start/end for edit. 
## Hero reveal
Low/eye-level angle as justified, original silhouette partly occluded by [foreground], reveal face or costume only at the intended beat, restrained expression, motivated rim light, one controlled camera move.
## Comedy reaction
Static medium close-up, subject notices [off-screen event at defined direction], half-beat pause, minimal expression change, return to action. No exaggerated acting unless requested.
## Audio
Generate separately when possible: [setting] room tone, [specific footsteps/cloth/door/vehicle], [emotional arc of original music], [tempo range if helpful], [silence before payoff]. Do not reproduce an existing song or clone an unauthorized voice. Use rights-cleared music selected by user. 
## Targeted correction
Keep [approved identity, costume, composition, location, lighting] unchanged. Fix ONLY [specific error] by [simple adjustment]. Start [pose], end [pose]. Compare against canonical reference. Record new prompt version and reason.
