# Unsolved Ink - how every Short is made
YouTube channel ID UCKtQwpJvwxRFs1e5d0WLqmA (was ClayBurst until 2 Jan 2027; the owner stopped ClayBurst for good). Real mysteries from around the world, told with 2D ink stickmen that have real depth and light.

## The owner's wishes (2 Jan 2027, in his words)
"highly detailed animation (just stickmans)", "its like 2d-3d mixed", "very good environment and lighting", "nothing should be illogical or broken, there should be physics and realism", "voice with emotions, human like", "make more interesting unstoppable hooks so it's impossible to skip", "eye catching thumbnails", "upload every video as short", "2 videos a day". He approved case 001 (D.B. Cooper): match it or beat it.

## Rules
- Only Shorts, 1080x1920, 60 to 110 seconds. English. Two a day, 18:00 and 21:00 IST.
- Only our own code and free tools. Voice: Chatterbox (voice/). NEVER ElevenLabs, Higgsfield, vidIQ generators or any paid service. Music and sounds from mix.py only.
- TRUE: every fact in the script stands in two good sources (one official or an encyclopedia), opened and read. Sources go into LOG.md. Say "legend says" for legends and "nobody knows" when nobody knows. Never invent a quote. What we draw may be a reconstruction, never a false claim.
- No case where a living private person is accused, no suspects by name unless convicted, no recent tragedies with grieving families, no crimes against children, no gore, no method of self-harm. People who were real are drawn as our stickmen, not as portraits.
- Avoid the words kill, murder, death, dead, blow, bomb, suicide in script, title and description (reach and limits); say vanished, lost, never came home.
- Look at cases/ and LOG.md: never the same case, and not the same kind of place or mystery twice in a row (sea, sky, heist, signal, lost place, strange person, strange object, code). Change country every time.

## Lessons (add here, short)
- 2 Jan 2027, the owner: "use good titles and hashtags that attract more viewers". Title: under 65 characters, a number or a year plus "nobody knows why", words people search for. Hashtags: #shorts #mystery #history, one for the case, #unsolvedmysteries. Tags: the search names of the case first.
- Old times: engine/old.js has a street of half-timbered houses, a market with cathedral, stage, crowd (stamped sprites, 80 dancers are cheap), light moods O.mood('gold|noon|dawn|dusk|night'), drum, pipe, shoe, candle, notes. dance.js gives a dancing pose. cast.js has skirt(), beret(), beard(), gowns, coifs. Do not use this town again in the next cases: a new place for every case.
- Memory is 8 GB: never run previews or renders while tts.py runs (the system stops one of them without a word). Render with `node --expose-gc render.js 0 2`; start it again if a worker is gone, finished shots are skipped. After a change of timeline.js delete the seg files whose length changed.
- align.py now puts the script's words into the captions. It prints what whisper heard: when it heard something wrong at the start of a line, correct align.json by hand before rendering (compare all words).
- Voice a little faster: `ffmpeg -i raw.wav -filter:a atempo=1.06`, before align.py. About 280 words then give 103 s.
- Silence can be the sound idea: case 002 has no music until the story has music.

## The hook (most important)
- Load the skill hooked-story-writer. Write FIVE first lines of different types, score them, keep the best. The line is an impossible fact plus an open question in under 5 seconds: "The FBI hunted this man for forty-five years... and never even learned his real name!"
- The voice starts within 0.1 s (LEAD in timeline.js). Frame 0: a big face or the impossible thing, already moving, bright. A snap zoom or jolt in the first 0.5 s. First cut before 2.7 s. The second shot adds a number or proof (years running, ???, a stamp).
- No date, place or "in this video" in the first line. The date comes after the hook.
- Every 8 to 12 seconds a new question or surprise; change the picture every 1.3 to 4 s, never over 6 s. One near silence before the biggest turn.
- The last line turns to the viewer and leads back to the first picture, so that a replay feels natural.

## Thumbnail (thumb.js)
Load the skill scroll-stopping-thumbnails. One huge face with attitude (40 to 50 % of the picture), the strange object close, the scene of the mystery behind; warm rim light against a cool background (or the reverse); 2 to 4 words in two lines, white and yellow, at y 1430 and 1605, width under 960 px. The words must not repeat the title. Other colours and pose than the last three. Look at it at 120 pixels wide.

## Making a case
1. `bash unsolved-ink/setup.sh` (about a minute). Work in /home/claude/work. The newest case is copied as a template: shots.js, timeline.js, lines.json, mix.py, thumb.js. Replace their content, keep the structure.
2. Facts, script of about 190 to 240 words in 15 to 18 lines, then lines.json: id -> [voice, text, exaggeration .5-.8, cfg .35-.45, temperature .7-.8, seed]. Feeling per line; commas, dots and ! guide the voice. Voices need ref_NAME.wav: nar (narrator, always the same) and coop (deep man). A new character voice: make a 10 s reference with Kokoro (ref.py) and download the Kokoro files as vsetup does (github.com/thewh1teagle/kokoro-onnx release model-files-v1.0).
3. `. vv/bin/activate; python tts.py; python align.py`. Delete vo/NN.wav first for lines that changed (the template's wavs are not copied, only its text). align prints what whisper hears: it must be the script word for word, otherwise new seed.
4. shots.js: one function per shot, X.name=(g,t,d,ev)=>{}. New sets for every case, in sets.js style. 22 to 32 shots. Engine in ink.js:
   look(camera,target,zoom), shake, box, poly, line (all 3D, metres, y up, z into the picture, ground y=0); person(g,cast,{p,yaw,lean,side,hip,head:[yaw,pitch,roll],hands,feet,grip,held,mid,over...},{mouth,brow,mad,lid,look,gl}); yaw 0 looks at the camera, + turns to the left of the picture; walk(phase); S.sit(x,z); S.light({...}) BEFORE the people of each shot; beam, glow, dust, S.cl clouds, S.trees, S.jet, S.gear; post(g,t,{grade}) at the end of each shot. zoom 1.5-2.2 so that people are big.
   New people go into cast.js (clothes turn with the body: pl([[angle,height],...],colour)).
5. LIGHT: one clear main light with a reason (window, lamp, moon, torch, screen), one warm and one cool colour, rim light on, beams and dust in the air, a real floor shadow from LIGHT.floor. Never flat, never muddy.
6. Look: `bash /tmp/o/pv.sh m1.jpg name:time:length ...` makes a contact sheet in /tmp/o. Look at EVERY shot at 1 to 3 times, at least two rounds. Then a film sheet at one picture a second.
7. LOGIC AND PHYSICS CHECK, shot by shot against the sentence: does the picture show exactly what is said? right year (no barcode in 1971)? clothes and objects continuous from shot to shot? things held, tied or standing, never floating? falls speed up, cloth, rope and bags swing late, heavy things are slow? feet on the floor, seated knees at 90 degrees? shadows away from the light and never across the camera? people on the right side of doors and stairs, wheels under planes, oars in water?
8. timeline.js: shots start at words (w(line,'word')); events (ev) too. render.js: `node render.js 0 2` and `node render.js 1 2` in the background (two workers, about 7 minutes). Lip sync: a shot named whisper uses env07.json (loudness of a voice line, 60 per second); generalise it when more people speak.
9. mix.py: every visible action has its sound; own score in another key, tempo and mood for each case. Then `bash fin.sh` (change the output name). Check: length, -14 LUFS, peak under -1, size under 95 MB, captions never over a face, frames 0, 15, 30 and 75.
Captions sit at y 1395. Keep faces and important things between y 150 and 1330.

## Publishing
- New branch videos-YYYY-MM-DD-cNNN of this repo (public) with only the mp4 and jpg. Link https://raw.githubusercontent.com/Nawajis78/clayburst-videos/BRANCH/FILE must answer a range request with 206.
- Sheet "ClayBurst Uploader" 1jbUuQEdC7VOW7fLBOxCvT407gZ-hU-5dlzebTl1VelA, tab Sheet1, columns A-K: Status, Title, Description, Publish at, Video link, Thumbnail link, Video ID, Message, Session, Tries, Tags. Next row below the last used one, G-J empty, WAITING last. Times like 2027-01-03T18:00:00+05:30.
- Title: under 90 characters, an impossible fact without the answer, 0-1 emoji, no #. Description: 2-3 lines that open the question, one question for the comments, "Unsolved Ink: real mysteries from around the world, drawn in ink. 2 new cases every day.", "Based on the real ... case (sources). Animated reconstruction.", 4-5 hashtags with #shorts.

## Ideas (check the facts first)
Mary Celeste (Atlantic, 1872), Flannan Isles lighthouse (Scotland, 1900; much told about it is invented, say so), the Wow! signal (Ohio, 1977), the dancing plague (Strasbourg, 1518), the Max Headroom broadcast (Chicago, 1987), the Gardner museum heist (Boston, 1990), Roanoke (1587-90), Kaspar Hauser (Germany, 1828), the Voynich manuscript, Oak Island (Canada), Agatha Christie's missing 11 days (England, 1926), the Irish Crown Jewels (Dublin, 1907), Percy Fawcett (Brazil, 1925), the Amber Room, the Antikythera machine (Greece), Roopkund lake (India), Kuldhara village (India), Nazca lines (Peru), the Lost Dutchman mine, the Monkey Man of Delhi (2001).
