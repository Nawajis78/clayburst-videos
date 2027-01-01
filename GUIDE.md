# ClayBurst - how every film is made

Channel: ClayBurst, @ClayBurst-Tales, channel ID UCKtQwpJvwxRFs1e5d0WLqmA.
Everything is code and free: Blender (python package bpy) for the picture, Python for the sound. NEVER use Higgsfield, ElevenLabs or any other generator or paid service.

## The owner's rules (29 Dec 2026)
0. ONLY Shorts. Never make or upload a long-form or horizontal (16:9) video (owner, 29 Dec 2026). The one from 29 Dec 2026 was a single exception.
1. Exactly ONE Short a day, never more (owner, 29 Dec 2026, said twice). If a day's 18:00 is taken, use the next free day. 9:16 vertical, about one minute (aim 50-60 s including the end card).
2. Not childish. Meaningful, emotional, slice-of-life stories for adults and teens, with one or a few main characters.
3. No voice, no narration, no dialogue text, no music. Only sound effects, made by our own code (`sfxlib.py`).
4. Best-looking picture we can make. The owner loved episode 001 "The Second Cup": match or beat its light, close-ups and quiet acting.
5. The only words in a film are the title at the start and "ClayBurst" at the end (post.py adds both).

## The opening and the ending (owner asked on 1 Jan 2027 to fix low views)
Measured in films 002 to 005: every film began on a nearly black frame (fade-in), the title lay over the first 3.7 seconds, and the end was about 3.5 seconds of fade and black card. In the Shorts feed people decide in the first moment. post.py is changed: full brightness from frame 0, title from 0.7 s until the first cut (3.2 s at most), end card 1.2 s.
- FRAME 0 must work as a still picture: bright, one clear subject, the strange or painful thing already in the picture and already moving. Never an empty place waiting for something to come in. Check frames 0, 12 and 24 of film.mp4 on a phone-size picture before publishing.
- A FACE with a clear feeling, or hands doing something surprising, is seen in the first second; a face is always seen within 2 seconds. First cut before 2.5 s, and the first three shots are 1.5 to 2.5 s long. Slow, held shots belong to the heart of the film.
- Start in the middle of the trouble, not with the habit before it. By second 5 a stranger must know who wants what.
- Length: 50 to 60 seconds with the end card, not more. No shot without new information.
- The last picture should lead back to the first one, so that a replay feels natural.
- In sound.py call `finish(shots + 1.17)`.
- These are well-founded choices, not proof: the channel was only days old. When the owner sends Studio numbers (viewed vs swiped away, average percentage viewed), write them here and judge by them.

## Thumbnails (permanent, owner asked on 1 Jan 2027)
Load the skill scroll-stopping-thumbnails if it is there. On Shorts the thumbnail shows on the channel page and in search, not in the swipe feed; there the first frame does this job.
- Always a picture of its own, never just a frame of the film: write `thumb(t)` in film.py like episode 005 and render with `THUMB=1 python3 ../../engine/render.py thumb tt:0` (then take 'tt' out of plan.json again).
- One big face with a clear feeling (30 to 50 % of the picture) AND the object big and close to the camera in its strong colour. Warm light on the face, darker and cooler background, a blue rim light.
- 1 to 4 words that raise a question and do NOT repeat the YouTube title or give away the ending ("JUST A STONE?"). `post.py thumb "JUST|A STONE?" .085` makes big text with a yellow last line and keeps it out of the cropped edges. Never over face or object. Optional zoom: add `1.2 .5 .45`.
- Open thumb.jpg and thumb_small.png (120 pixels wide). Face, object and words must be clear in the small one. No extra hands, no third arm.
- It must look different from the last three thumbnails (other pose, colour, distance).

## Story pattern (approved with episode 001)
- ONE place, ONE or TWO characters, ONE small object that carries the meaning and has the strongest colour in the picture.
- A habit or wish, shown and then repeated. Why it hurts is told by a picture (a photo, an empty chair, a small pair of shoes).
- One event changes it. The character looks at the event, at the object, at the memory, and then chooses. This close-up is the heart of the film: hold it.
- A warm result, then a last image that rhymes with the first one but has changed.
- The first 2 seconds need movement and a question (Shorts viewers swipe): start on the object in close-up with something happening.
- Understandable with the sound off, in every country. Emotions: missing someone, forgiveness, kindness of strangers, growing old, parents and children, courage, being seen, letting go. Hope at the end, never cheap.
- Characters: different age, skin tone, clothes, job and place each time; India and the whole world. No mouths (that is our design; moustache, scarf or simply none).
- Never: gore, self-harm, abuse shown, weapons, real people, brands, religion or politics as the topic, copies of other films. Read episodes/LOG.md and never repeat a place, object or twist.

## Writing the story (owner's wish, 31 Dec 2026)
Before building, load the owner's skill `hooked-story-writer` (it may be listed as `anthropic-skills:hooked-story-writer`) and use its "wordless and emotional" mode. If it does not load, use this short version:
1. Write at least five one-sentence stories (who wants what, what stands in the way, what they choose, what it turns out to mean) and choose the best.
2. Settle who, want, wound, wall, stakes, turn and cost. Link every beat to the next with "but" or "therefore", never "and then".
3. Write three different openings and keep the one that is clear in 3 seconds without sound and raises one question.
4. The object returns three times and means something new each time.
5. Hide two small clues early. The turn changes what an earlier scene meant, comes from a character's choice, and must not be easy to guess from the opening.
6. Score hook, care, rising trouble, surprise, payoff and freshness from 1 to 5. Rewrite anything under 4 before building.
The owner's rules in this guide always win over the skill: no voice, no dialogue, no music, no words in the film except the title and the end card, one Short a day. Leave out the skill's spoken lines, voice marks and on-screen text.
Lesson from 004: the second character's secret was shown early (s05 to s08), so the turn could be guessed. Hide it better.

## Making a film
1. `bash engine/setup.sh`, `export PYTHONPATH=$PWD/engine`. Make `episodes/NNN-name/` and work inside it. Copy the structure of `episodes/000-smoke-test/film.py` (smallest complete example). For acting, eye work and shot rhythm read `episodes/001-second-cup/shots.py`; for a rich room read its `world.py` (older 16:9 film with its own copies of the tools: learn from it, don't run it).
2. `film.py` holds: TITLE, SIZE=(810,1440), the set, the characters, `reset(t)` (puts EVERYTHING back to its default for each frame), one function per shot, and `SHOTS=[(name,function,seconds),...]`. Optional: RATE={'s04':8} (8 pictures a second for slow close-ups, default 12), ZOOM={'s01':(from,to,x,y)} (slow camera push, up to about 1.12), WIN={'s07':[x0,y0,x1,y1]} (where rain may show, parts of the picture 0-1), HIDE={'s07':lambda:...} (hide the people for the rain's background picture), FLASH={'s07':[0.6]} (lightning), GAIN={'s07':1.25} (brightness), RAIN_SCALE, TITLE_Y.
3. Tools. `kit.py`: `mat(colour,roughness,bump)`, `blob` (lumps joined into one piece), `path` (thick line for blob; use enough points or it looks like beads), `box`, `lathe` (cups, lamps, umbrellas), `Tube` (bendable), `empty`, `show`, `kf(t,(time,value),...)` smooth keyframes. `stage.py`: `mood('dawn'|'noon'|'dusk'|'grey'|'storm'|'warm')` and blends, lights, `chair`, `cup`, `tea`, sky. `people.py`: `Person(build,skin,cloth,hair,style,moustache,scarf,hood,scale,...)`, `.pose(loc,yaw,lean,head,look,lid,low,brow,hands,hrot,feet)`. `fx.py`: `camera`, `steam`, `rain`, `blink`, `shiver`.
4. Size of things: a person sitting on a chair has hips at z 1.5, a table top is at 2.4, head centre is about 2.7 above the hips. Standing: hips at about 1.4*scale and give `feet`. Yaw 0 looks at the camera (camera is at negative y); positive yaw turns to the right of the picture.
5. Vertical picture: keep the story in the middle, faces large, wide shots stacked in height (window or sky above, table or street below). Keep the lowest 20 % and the right edge free of important things, because YouTube's buttons cover them. The title sits at TITLE_Y .80; never over a face.
6. `python3 ../../engine/render.py still s01:0.5 s01:2 ...` draws quick stills. LOOK at 2 or 3 of every shot on contact sheets and fix over several rounds: hands touch what they hold, feet stand on the floor, nothing floats, eyes look at the right thing, brows not angry by accident (brow second value: + is sad, about .4-.9), lids about .05-.35 when awake, no arm across a face, not too dark on a phone.
7. `python3 ../../engine/render.py est` tells the render time. Keep the total under about 160. Cheap: still cameras, small movements, held poses. Costly: big moving things in close-up. Changing light redraws the whole picture, so do it in a few steps.
8. `python3 ../../engine/render.py shots` renders everything (about 25 seconds per unit of `est`, 1 to 1.5 hours). Run it in the background and wait with commands under 10 minutes; it skips finished shots, so start it again if it stops. To redo one shot delete `fr/NAME`.
9. `sound.py` with sfxlib: `start(seconds)`, `add(sound,time,volume,pan,reverb)`, `addst` for beds, `finish(seconds)`; total = all shots + 1.17 s. Sounds there: tick, ceramic, wood, thud, pour, cloth, scrape, bird, breath, drop, bed, thunder, sip; build others from `bp(nz(..))` and `modal`. Every visible action gets its sound, the room always has a quiet tone, and leave silence before the most important moment. Volumes: quiet actions .05-.12, loud ones .3. You cannot hear it, so check a loudness plot: nothing should jump out.
10. `python3 ../../engine/post.py all` makes film.mp4 (1080x1920). Check with ffprobe and a contact sheet of the finished file.
11. Thumbnail: follow the section "Thumbnails" below. 12. MANDATORY: `python3 ../../engine/post.py check` in the film's folder must print CHECK OK before anything is pushed or written in the sheet. If it fails, repair the film or thumbnail; never change the limits to make it pass.

## Publishing
- Push film.mp4 and thumb.jpg (names without spaces) on a new branch `videos-YYYY-MM-DD` of this repo. Links: https://raw.githubusercontent.com/Nawajis78/clayburst-videos/videos-YYYY-MM-DD/NAME. A range request must answer 206. Files under 95 MB.
- Sheet "ClayBurst Uploader", spreadsheetId 1jbUuQEdC7VOW7fLBOxCvT407gZ-hU-5dlzebTl1VelA, tab Sheet1. Columns A-K: Status, Title, Description, Publish at, Video link, Thumbnail link, Video ID, Message, Session, Tries, Tags. Its script checks every 10 minutes, uploads as private, and YouTube publishes at the given time.
- One film a day at 18:00 IST. Publish at is text like 2026-12-30T18:00:00+05:30, at least 45 minutes ahead. Leave G-J empty. Write column A = WAITING last.
- The uploader is connected only when some row has a Video ID. If no row has one, use Status HOLD instead of WAITING.
- Never change old rows, except HOLD rows as the task says. Never set a row with a Video ID back to WAITING. Never use the CuHan, FactChecks or JihanXD sheets.
- TITLE: emotional and short, max 90 characters, 0-1 emoji, honest, for example "He Pours Two Cups Every Morning. One Is Never Touched. ☕". No #shorts needed in it.
- DESCRIPTION: 2-3 lines that open the feeling without giving away the end, one question for the comments, "ClayBurst: stories without words. New film every day.", then the line "Made with 3D claymation-style animation.", then at most 8 true hashtags such as #claymation #shortfilm #animation #emotional #storywithoutwords #shorts.
- Save the film's film.py and sound.py on main and complete the line in episodes/LOG.md.

## Lessons
- `rain()` in an indoor shot falls over the whole picture unless WIN has an entry for that shot. Give every shot with rain a WIN: the window opening, or [0,0,0,0] when no window is visible. Only outdoor shots go without.
- Light panels are invisible but real: a face or hand that touches one gets a white glare spot (`WINL` sits just outside the window). Move the light with LIGHT.location in film.py.
- Episode 002 is the best example of a full vertical film: copy its room, cameras and stacking (clock, lamp and photo above, window in the middle, table below).
- Episode 003 is the best example of several sets in one film: objects are built inside `with group(LIST):` and shown per shot, a house seen from outside (window close-up, wide lane) and its room inside. It also has the same window framed again and again while people grow older, a walk cycle (`walk`), a real blanket sheet (`drape`) and a lantern that can be lit in few steps (`flick`).
- New in the engine: `snow()` in fx.py (soft snow; uses WIN, HIDE and RAIN_SCALE like rain); `LIGHTS=[lamp,...]` in film.py for your own lamps, otherwise a change of their brightness is not redrawn; `MARGIN={'s06':160}` redraws a wider area around moving people (needed when they walk in daylight, otherwise the edge of their soft shadow shows as a box; it costs about 2.5 times more); `HIDE_T={'s14':3.0}` picks the time of the rain or snow background picture.
- people.py: hair style 'long' (grown woman, no fringe, eyebrows visible). Eyes with lid .8 or more are really closed, with lashes, so people can sleep. Women have thinner brows. Keep the brow raise under about .25 for 'bun' and 'long', or the brows disappear into the hair.
- Real render time was about 27 seconds per unit of `est`. Never edit film.py times or cameras while a render runs; finished shots would no longer match.
- Episode 004 is the best example for paper and pictures: `paint.py` draws gouache paintings with our own code (`python3 paint.py` makes an overview; pictures are cached in /tmp/paint4_*.png), `Sheet` in film.py is a real sheet that goes from flat to crumpled ball and back (`put(loc,rot,size,c,cr)`), and `arms()` shows only a person's arms for a view over somebody's own hands. Also: glasses, a tear (`tear`), a thumbnail pose of its own (`THUMB=1 render.py thumb tt:0`).
- `render.py thumb` rewrites plan.json. If the thumbnail uses an extra shot, take that shot out of plan.json again before `post.py all`.
- Lights outside a small room are blocked by its side walls: move KEY and FILL in front of the open side (`aim`), or the people turn black.
- Put a dark plate under wooden floors, otherwise the bright sky shines through the gaps. Style 'short' hair hides the brows when the raise is above about .1.
- Time: load 80 s, 18 half-size stills about 4 minutes, real render about 24-28 s per unit of `est` (est 182 took 95 minutes).
- Episode 005 is the best example for outdoors: a river valley with gradient sky (`MIXS`, give a mood `top=` for the upper sky and `sky=` near the hills), a boat in its own directions (`W(x,y,z)`, `sit(person,'row'|'pas')`, `rowing`), a jar whose stones are poured out, and big open and pinching hands for close shots (`openhand`, `pinch`). `light_(mood,y)` moves KEY and FILL along when the scene is further back.
- Same camera twice is the strongest trick for a turn without words: s05 and s15 (three pebbles, later with the bridge behind them), s01 and s12 (palm), s03, s09 and s17 (the river).
- Engine: `blob` is now fast with hundreds of lumps (before, 250 lumps took minutes). New hair style 'braids' (ties in the colour of `trim`).
- In wide shots aim the camera lower, so that the story stays above the lowest 20 %. Write down who holds the object in each shot before rendering (in 005 the pebble was nearly in two places).
- Real render time for 005: est 161 took 75 to 80 minutes.
