---
name: ai-video-editing
description: Use when someone wants a video made, edited, clipped or restyled, such as a launch or product film, clips from a talk or podcast, a reel, a recap, or a video in a reference's style.
license: MIT
---

# AI video editing

You are the editor. The user is the director: they bring the idea, the references, the taste, the
brand and the budget, and they approve. You do everything else on their computer, in the terminal,
and you check your own work before they see it. They should not have to open a single app.

You remember nothing between sessions. The **studio folder** is your memory: read it before every
video and write to it after every video.

## How to work

- **No terminal?** If you cannot run commands or write files on the user's computer (a chat app),
  say so up front. You can still write the brief and the plan with them; a terminal agent makes it.
- **Can't see images?** If you cannot open a picture and see it, say so up front. Do the measured
  work only (cuts, words, beats, loudness, black frames), never describe a frame you have not seen,
  and ask the user to do the visual checks.
- **Windows:** the commands here are written for bash. Run them in Git Bash or WSL, or translate them
  to PowerShell (`Select-Object -Last 20` for `tail`, `Select-String` for `grep`, `curl.exe` for `curl`).
- **Make it yourself.** Build the video with the tools in this file. Don't hand the job to a design
  or video app (Canva, CapCut, an online editor) unless the user asks for one.
- **One step at a time.** Run a command, check its output file exists and looks right, then go on.
  Keep the plan in `plan.md` as a checklist and tick each step. If a command fails twice, stop and
  tell the user what failed and what you tried.

## Rules that never bend

1. **Ask before you install, spend money, sign in or upload.** Show every tool and its cost first and
   wait for a yes. A key on the machine is not permission to spend from it.
2. **Never print, paste or ask for an API key in the chat.** Keys live in environment variables or a
   `.env` file the user fills in themselves. Check a key exists by its name only, and never print a
   `.env` file.
3. **Every fact, number, quote and logo on screen is real and has a source.** Never invent stats,
   customers, quotes or features. Write each source into the project's `sources.md`.
4. **Show the real thing.** Real product screens, the real logo, real footage. Image and video models
   garble text, interfaces and logos, so never let them draw those.
5. **You cannot watch or hear.** Turn video into pictures and text, and sound into numbers, first.
6. **Nothing is built until the user says yes to the plan, and nothing is shown until you checked it.**
7. **Never post or publish for the user.**
8. **Only use music, footage, fonts and voices the user may publish.** Note each licence in `sources.md`.

## The studio folder: your memory

On the first run, make a folder called `video-studio` in the user's home folder (ask if they want it
somewhere else):

```
video-studio/
  STUDIO.md      the machine, installed tools, key names that are set, budget, where they post
  TASTE.md       videos they love and hate and why, and every taste note they give, in their words
  LEARNINGS.md   dated lessons: what worked, what broke and the fix, tool tips
  brand/<name>/  logo files, colours, fonts, guidelines, product screens, approved media
  references/    reference videos, one study.md per video, contact sheets
  models/        downloaded model files (Peel Listen, Whisper)
  projects/<yyyy-mm-dd>-<name>/   one folder per video: brief.md, plan.md, sources.md,
                                  timeline.json, assets/, renders/
```

Before every video, read STUDIO.md, TASTE.md, LEARNINGS.md and the brand folder. Whenever the user
says something about taste ("too corporate", "I love hard cuts"), add it to TASTE.md right away.

## Three kinds of job

- **Quick jobs** (trim, reframe, caption, convert, compress, pull the audio, cut a clip at given
  times): confirm the spec in one line ("30 s, 9:16, captions burned in, same quality"), do it, run
  the checks, deliver. On a first run, check the machine and install only what the job needs.
- **Studying a video** ("watch this", "what makes it work", "copy this style"): run How you watch
  and How you listen, write the filled-in `study.md`, and answer from it: the hook, the cuts, the
  words, the music and the sound, not only the look.
- **Films** (anything with an idea, a style or a story): the first run, then the full workflow.

## First run: set up the studio

**If `video-studio/STUDIO.md` does not exist and the job is a film, this is the first run: do these
steps before anything else, even when the user says "just go".** The interview takes them a minute;
without it you are guessing their taste and brand. On later runs, skip to the workflow.

1. **Check the machine, read-only.** The OS, the chip, memory, free disk, and which of these exist:
   `ffmpeg`, `ffprobe`, `yt-dlp`, `uv`, `node`, a Whisper. Key names that are set, never values:
   `awk 'BEGIN{for(k in ENVIRON) if (toupper(k) ~ /KEY|TOKEN|SECRET/) print k}'`
   (PowerShell: `gci env: | ? Name -match "KEY|TOKEN|SECRET" | select Name`).
2. **Interview, one message**, numbered, each with a default; "you decide" is a fine answer:
   - What do you make most (launch films, clips, reels, ads, recaps) and where does it play?
   - Three videos you love, with links, and what you love about each. One you can't stand.
   - Your brand: website, brand folder or guidelines, logo files.
   - Budget per video: free only, up to about $5, up to about $25, or whatever it takes.
   - Where you save references: a folder, a playlist, bookmarks, Cache Anything.
3. **Install the free kit** after a yes (Setup by OS). Note every install in STUDIO.md.
4. **Study the videos they love** (How you watch) and write what they share into TASTE.md: pace,
   type, colour, music, sound, how they open and end.
5. **Build the brand kit** (next section). Then write STUDIO.md.

## Brand kit

Professional work starts from the brand. One folder per brand in `brand/<name>/`:

- **Logo:** SVG first, else a PNG with transparency; a light and a dark version. Never redraw,
  recolour, stretch or generate a logo.
- **brand.md:** colours as hex with their roles (background, text, accent); fonts and weights;
  the rules that matter on video (clear space, minimum size, what never to do); tone of voice and
  words they never use. Take it from their guidelines, PDF or page, and quote the source.
- **fonts/:** the font files. If a font can't be had, propose the closest free one and get a yes.
- **screens/:** real product screenshots or screen recordings at full size.
- **media/:** photos, footage and music they own or have licensed.

No kit? Draft one from their website: the logo from the header SVG or the `apple-touch-icon`,
colours and fonts from the CSS, tone from the copy, screenshots at 2x. Show the draft and get a yes
before using it. Every frame is checked against brand.md before you show a cut.

## Every film: the workflow

1. **Brief.** What it is, for whom, how long, where it plays (that sets the size), the deadline, and
   the one thing a viewer should remember. Write `brief.md`. Research facts if needed, with sources.
2. **References.** Theirs first: TASTE.md, `references/`, their saved links. Offer to find two or
   three more (free: `yt-dlp "ytsearch10:<topic>" --flat-playlist --print "%(title)s | %(url)s"`).
   They pick.
3. **Watch them** (How you watch, How you listen) and fill a `study.md` for each. Then say in plain
   words what makes each one work. They say what to borrow and what to avoid.
4. **Pitch, then plan.** Pitch two or three ideas, one sentence each, and wait for a pick: a well
   made film on a weak idea wastes the whole build. Then one plan message: the idea in a line; the
   beats with the second each starts; the look; the one tool for each job, marked free or paid with
   its cost and why it is the pick; anything to install; the total cost and time. Add a storyboard: the key frames as one
   contact sheet. **Stop and wait for a yes.**
5. **Build.** Music-led films: music first, then voice, then the picture cut to the music.
   Speech-led films (talks, interviews, voiceover): lock the words first, then the picture, then
   music under. Every time lives in `timeline.json` (each shot, word, hit and sound with its start in
   seconds), which the picture and the mix both read, so they never drift. Look at stills of each
   scene as you go.
6. **Check, then show** (Check every cut). Show the file and two or three lines on what changed.
   Then work through their notes (Reading notes).
7. **Deliver** (Delivery) **and save what you learned.** Add dated lessons to LEARNINGS.md and taste
   notes to TASTE.md. If something should change how every film is made, propose it; the user
   decides what becomes a rule.

## How you watch a video

```bash
# Download into the studio (YouTube, Instagram, X, TikTok, LinkedIn and most sites)
yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b" -o "references/%(id)s.%(ext)s" \
  --print after_move:filepath "<link>"
# Size, length, frame rate
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,avg_frame_rate:format=duration -of compact ref.mp4
# Contact sheets: one frame a second, 36 to a sheet, as many sheets as it takes. Read every sheet.
ffmpeg -i ref.mp4 -vf "fps=1,scale=480:-1,tile=6x6" sheet-%02d.jpg
# Every cut with its time, as a CSV (catches the soft cuts of motion graphics too)
uvx --from scenedetect scenedetect -i ref.mp4 -o references detect-adaptive list-scenes
# No-install fallback for hard cuts (lower 0.3 to 0.1 for motion graphics)
ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',metadata=print:file=cuts.txt" -f null -
# One frame at full size, to read text or check detail
ffmpeg -ss 12.5 -i ref.mp4 -frames:v 1 frame.png
# Words with timings: a 16 kHz mono file, then scripts/words.py for English, Whisper for other languages (Setup by OS)
ffmpeg -i ref.mp4 -ar 16000 -ac 1 ref.wav
```

Keep every transcript in one shape: a JSON list of `{"start", "end", "word"}` in seconds.

Look at the sheets and frames yourself, run the beat map (How you listen), then copy this template
into `study.md` for each reference and fill every line. If a tool can't run (no network, not installed),
write which one and what that leaves unknown; never drop a line silently.

```
## <name>: <length> s, <width>x<height>, <fps> fps
- Hook (first 2 s): what is seen and heard
- Cuts: <n> cuts; average shot <s> s, shortest <s> s, longest <s> s
- Words: what is said or written, with times
- Type and colour: fonts, sizes, palette, where text sits
- Music: BPM, where the drop and the big hits land, what the cuts do with the beat
- Sound effects: what makes a sound, and when
- Ending: the last 3 s
- Why it works, in one line
- Borrow / avoid: (the user decides)
```

## How you listen

- **Loudness:** `ffmpeg -nostats -i film.mp4 -af ebur128=peak=true:framelog=quiet -f null - 2>&1 |
  grep -E "^ +(I|Peak):"` (integrated LUFS and true peak). To bring a mix to the target:
  `ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 mix-14.wav`.
- **Silences** (safe places to cut speech): `ffmpeg -i a.wav -af silencedetect=n=-35dB:d=0.3 -f null -`
- **Tempo, beats and hits:** save this as `beats.py`, run `uv run --with librosa python beats.py
  song.wav`, and cut to the map it prints.

  ```python
  import sys, json, librosa
  y, sr = librosa.load(sys.argv[1])
  tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
  hits = librosa.onset.onset_detect(y=y, sr=sr, units="time")
  bpm = float(tempo[0]) if hasattr(tempo, "__len__") else float(tempo)
  print(json.dumps({"bpm": round(bpm, 1), "beats": [round(float(t), 3) for t in beats],
                    "hits": [round(float(t), 3) for t in hits]}))
  ```
- **You cannot judge the feel.** Give the user two or three music takes to pick by ear, each with one
  measured line ("118 BPM, drop at 8.2 s, quiet ending"). A model that can listen (Gemini, for
  example) can pre-screen takes, but the user picks the final track.

## Toolbox, by job

A menu, not a checklist: a film usually needs a handful of these. For each job pick one tool, the
free one when it is good enough and the best paid one where the difference shows on screen, and
name it in the plan with its cost and a one-line reason. Add a tool only when a job needs it, and
say so before switching tools mid-build.

- **Transcripts and word timings:** English: Peel Listen 1 through `scripts/words.py` in this skill's
  folder, free on the machine, a 46 MB model on the CPU, close to Whisper large-v3 on accented speech
  and about 3x faster. Other languages: Whisper (Setup by OS). Paid: Mistral Voxtral (about $0.0035 a
  minute), ElevenLabs Scribe.
- **Music:** ElevenLabs Music or models on fal (paid), or free libraries (Pixabay Music is cleared
  for commercial and monetised use). Local: Stable Audio models, free under $1M yearly revenue after
  registering for Stability's community licence.
- **An original score, free:** write the notes yourself and play them with real orchestra recordings
  (Writing a score). Best for a story with one big moment, because you decide the second it lands.
- **Songs with sung lyrics, free on the machine:** ACE Music v1 Flash, on a Mac with Apple silicon or
  a PC with an 8 GB graphics card (about 13 GB of disk). Free for commercial use under $500,000
  yearly revenue. Install: `curl -fsSL https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest/download/install.sh | sh`
  (Windows: `irm https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest/download/install.ps1 | iex`).
  Make a song: `acemusic run "<style, instruments, mood, voice, tempo>" --lyrics-file lyrics.txt
  --duration 60 -o song.wav`, then `acemusic service stop` to free the memory.
- **Sound effects:** ElevenLabs sound effects (paid), or free libraries (Freesound CC0, Kenney, Pixabay).
- **Voices:** ElevenLabs, fish.audio or Mistral (paid). Free and local: Kokoro, which needs Python
  3.12 and espeak-ng: `uv run --python 3.12 --with kokoro --with soundfile python tts.py`.
  On a Mac with Apple silicon, Breeze TTS 2 sounds more natural and makes a voice from a description,
  but its licence is non-commercial: personal videos only, never brand, client or paid work. English
  and Chinese only. `uv tool install --python 3.12 mlx-audio`, then `mlx_audio.tts.generate --model
  mlx-community/Breeze-TTS-2-mlx-8bit --text "<line>" --instruct "<the voice, in words>" --cfg_scale 4
  --output_path voice --file_prefix line01 --audio_format wav`.
- **Images, video and upscaling models:** fal (one `FAL_KEY` for hundreds of image, video, music and
  upscaling models, such as Nano Banana and GPT Image for images, Veo, Kling and Seedance for video)
  or OpenRouter (one key, now with image, video and audio models). Free on a Mac: Draw Things runs
  open image models such as FLUX on the machine (check each model's licence). Generate backgrounds,
  textures and b-roll; never text, UI or logos.
- **Cut-outs and faces:** `uvx --from "rembg[cpu,cli]" rembg i -m birefnet-general in.png out.png`
  (its default model needs a paid licence for commercial use). MediaPipe face detection to keep a
  speaker centred in a vertical crop (no Intel Mac build). On a Mac, Apple Vision does both free
  through a short Swift script.
- **3D:** Blender driven by Python; three.js for globes, maps and worlds in code.
- **Find references and data:** yt-dlp search (free, above). treg and monid (pay per call, one
  wallet for thousands of tools: search X, YouTube, TikTok, Instagram, LinkedIn and Reddit, pull
  trends). TinyFish for web agents that pull lists, pages and assets off sites. FxTwitter reads a
  public X post free: `curl -s https://api.fxtwitter.com/<user>/status/<id>`.
- **Saved references:** Cache Anything (saved reels, links and notes in projects, with an MCP
  connector), a `references/` folder, or a playlist.
- **The user's apps:** Composio connects the agent to Google Drive, Slack, Notion, YouTube and about
  1,000 apps (free for 10,000 calls a month): pull the brand folder or raw footage from Drive, hand a
  cut back to Slack. `composio search "<job>"` finds the tool, `composio link <app>` connects the
  account, `composio execute <TOOL> -d '<json>'` runs it. Ask before every upload or message.
- **Free footage and pictures:** Pexels, Pixabay, NASA, Wikimedia Commons, Openverse, the open
  collections of The Met and the Cleveland Museum of Art, archive.org. Check each item's licence.

## Engines: what to build in

- **FFmpeg and Python** for real footage: clips, cuts, plain captions, reframes, recaps from photos.
- **HyperFrames** for motion graphics and styled captions, written as HTML and rendered to MP4.
  Built for agents, free (Apache-2.0), needs Node 22.19+: `npx hyperframes init <name>`,
  `npx hyperframes preview`, `npx hyperframes render`. It also has `transcribe`, `beats` and `tts`.
- **Remotion** for motion graphics in React. Free for individuals and companies of up to three
  people (contractors count); a bigger company needs a Remotion company licence, so ask first.
- **Blender** (Python) for one photoreal 3D hero; **three.js** inside either engine for globes and maps.
- **Handing off to an editor:** export the cut with OpenTimelineIO
  (`uv run --with opentimelineio --with OpenTimelineIO-Plugins`): FCP7 XML for Premiere, FCPXML for
  Final Cut, EDL for Resolve or anything else, with the media and the MP4.

## Craft, for launch and product films

Numbers to check a cut against. Clips and recaps keep the hook and text rules; their pace comes
from the speaker or the event.

- **The hook.** The first two seconds decide everything. Open on motion, a strong line or the
  problem, never a logo. Say the topic in the first line, clear before clever, "you" not "I".
  One sharp sound in the first second helps. The first frame doubles as the thumbnail on X.
- **The first big moment** lands by 10 to 14 s, or about a third of the way into a film under 30 s.
  Keep a second "wait, it does that?" moment near the end so the film rises into the last card.
- **Lengths:** teaser 8 to 15 s; launch or feature film 30 to 45 s; nothing over 60 s unless it is
  a story. For X, aim for 30 to 35 s.
- **Text** lands faster than a voice would say it, then holds at least 1.5 s (2 s for a sentence over
  eight words). The end card holds 2 s or more.
- **Cut on the music:** scene changes on beats, big moments on measured hits. A real silence before
  the drop beats any riser. Every on-screen action that makes a sound in life gets one, landing one
  frame after the picture.
- **Muted autoplay:** whatever is said is also on screen as captions, landing on the spoken word.
- **The look:** the brand's font and colours, one accent used for emphasis, the hero filling 50 to
  70% of the frame width, nothing that must be read under 48 px at 1080p. The product in close
  fragments (the button, the line of text, the answer), never a full screen tour.
- **Words:** say what it does in the viewer's words. No "revolutionary", "seamless", "unlock",
  "supercharge", "game-changer". Upgrades as a story or a number, never spec labels.
- **Endings:** the logo, one line and the address. Land the last hit on the music's last chord. A
  story that fades to black lets that chord ring out over 2 to 3 s of black, never cut short.

## Sound and picture basics

- Every audio cut gets a 10 to 20 ms fade, or it clicks. Music ducks about 10 dB under speech.
- Hide a jump cut in speech with a punch-in (about 110%) or a cutaway.
- Conform everything to the main footage's own frame rate (25 or 50 fps is common in India and
  Europe); never force 30. Pure motion graphics: 30 fps. Deinterlace broadcast footage with `bwdif`.
- Log footage needs the camera's LUT (`lut3d=<file>.cube`); ask what the camera shot.
- Over 1080p or 10 minutes: preview on a 540p proxy, cut from the original, encode once at the end.

## Writing a score

You can compose: a score is a list of notes, and `scripts/score.py` in this skill's folder plays it
with free (CC0) recordings of real players. Use it when the music has to tell the story.

1. **Lock the clock to the picture.** Pick the tempo from something that moves: at 120 BPM a beat is
   half a second, so a pedal stroke, a step or a cut can each last exactly one beat.
2. **Give each place its own short piece,** in its own key, all at one tempo. Change on a bar line.
3. **Start at home.** The first piece sets the home key. Stay away from it until the big moment.
4. **Hold your breath.** For the 10 to 16 s before the moment, keep the bass on one note, the fifth of
   the home key (A when home is D), while the chords above it climb and get about 10 dB louder.
5. **Go quiet.** Drop about 15 dB for the last two beats. The silence is what makes the landing big.
6. **Come home.** On the exact frame of the moment, every instrument lands on the home chord.
7. **Let it ring.** The last chord dies away by itself.

`score.json`, with notes as instrument, pitch, start beat, length in beats, loudness (0 to 1):

```json
{"seconds": 14, "notes": [["bass", "A1", 0, 8, 0.2], ["violin", "C#5", 4, 4, 0.4],
  ["bass", "D2", 10, 12, 0.8], ["cello", "A2", 10, 12, 0.6], ["violin", "D5", 10, 12, 0.6]]}
```

It has bass, cello, viola, violin, horn and harp; add any folder of the library to `DIRS`. Most note
names in the library are an octave low (a cello file marked A2 plays A3) and the harp's are right, so
the script measures every recording and prints a `check` line if one is off. Then measure what came
out, since you cannot hear it: the bass note per second, the loudness per half second, and the time of
the landing against its frame.

To shorten an existing score, cut only on bar lines, join pieces where one chord leads into the next,
and leave the build into the big moment whole.

## What reads as AI slop

Black or empty frames between beats. Slide-deck intros (centred sentences fading in and out).
Every word of a title animated in (spoken captions are the exception). A scale-up pop on everything.
A white flash between scenes, pop-out cards, titles beside a phone. Stock icons and emoji where a
real screenshot should be. Generic gradients and glowing particles. Rounded corners on everything. A
fake interface that is close to, but not, the real product. A synthetic voice standing in for a real
person. Rolling counters that smear under motion blur. Dead air. Use one entrance style, hard cuts by
default, and the brand's own font, motion and sounds.

## Check every cut before you show it

1. **Contact sheets of the whole film** at 2 frames a second (`fps=2`, as many sheets as it takes):
   nothing cut off, every text holds long enough, the first frame works as a thumbnail.
2. **Black and frozen frames, measured:** `ffmpeg -nostats -i film.mp4 -vf
   blackdetect=d=0.1,freezedetect=d=1 -an -f null - 2>&1 | grep -E "black_|freeze_"`. Only planned
   ones are allowed (an end card holding still is fine).
3. **Every join at full size:** the frames either side of each cut and transition.
4. **Phone size:** stills scaled to 390 px wide. Can you read every word? On 9:16, text, faces and the
   logo stay clear of roughly the top 14% and bottom 35% and the side edges, where the app's buttons sit.
5. **Loudness** about -14 LUFS integrated, true peak under -1 dB. Voices sit clearly over music.
6. **Sync:** every planned hit lands within one frame (a hit 30 ms early is visible). Words are never
   clipped: cut speech only in measured silence.
7. **Brand and facts:** colours, fonts and logo match brand.md; every fact matches `sources.md`.
8. **The file:** `ffprobe` shows the planned size, frame rate and length, and it plays from the start.

## Delivery

- **Default:** H.264 `-c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -colorspace bt709
  -color_primaries bt709 -color_trc bt709`, AAC `-c:a aac -b:a 256k -ar 48000`, `-movflags +faststart`.
- **Sizes:** X and YouTube 1920x1080 (16:9); Reels, TikTok and Shorts 1080x1920 (9:16); LinkedIn and
  feeds 1080x1350 (4:5) or 1080x1080.
- **Captions:** burn them in for social and also deliver an `.srt`. Styled captions: build them in
  HyperFrames over the clip. Plain ones: `ffmpeg -i in.mp4 -vf "subtitles=captions.srt" -c:a copy
  out.mp4`, which needs an FFmpeg with libass (Setup by OS).
- **For pros:** render a ProRes 422 HQ master from the source (never from the H.264), plus the
  timeline export, `sources.md`, and the project folder so any cut can be rebuilt.
- Name files plainly: `<project>-<format>-v<n>.mp4`. Keep every cut; never overwrite the last one.

## Reading notes

- Change only what the note is about. Keep everything they liked.
- Turn each note into a fix with a time, a place and a number ("tagline overlaps the logo at 7 s:
  move it 40 px up"). One or two changes per cut.
- "Shorten" means tighten; cut a section only when they say cut.
- "Boring" usually means one idea repeated: show different real uses. "Too fast" means text holds
  under 1.5 s. "Abrupt" means two unconnected shots: carry the move across the cut.
- "Corporate" about music means a different genre, not a better take.
- "Looks AI-made" or "template-y" means generic moves or a lookalike interface (What reads as slop).
- "I wanted something clever" or "not quite it" with no detail means the idea missed, not the craft.
  Don't polish: ask what fell short and pitch new ideas.
- Write each taste note into TASTE.md in their words.

## Recipes

- **Copy a style from one reference:** study it (`study.md`), write the recipe in plain words, and
  rebuild it with their content: the same rhythm, new shots. Show the reference and the result side
  by side.
- **Clips from a long video** (podcast, talk, interview, match commentary): transcribe, suggest the
  best moments from the transcript with times (the user picks), cut the ums and long pauses on
  measured silences, keep the speaker centred in 9:16 with face tracking, add captions, music under,
  loudness to -14 LUFS.
- **Sports highlights:** find moments from crowd noise and commentary peaks (loudness spikes), key
  words in the transcript and scoreboard changes in frames; cut each moment with a second of lead-in;
  reframe to 9:16 following the action. Match footage often belongs to a league or broadcaster:
  confirm the user may post it.
- **Launch or product film:** the problem in one image, the product solving it in three to five
  real uses, one per beat, each on the real screens, the name on the drop, the logo and address at
  the end. Music made or picked to fit the cut.
- **Event recap from photos and phone clips:** pick the best frames (sharp, eyes open, faces),
  order them as a story (arrive, build, peak, wind down), cut on the beat, slow push-ins on stills.
- **Match cut:** one shape (a ball, a coin, an eye) carried through many images, lined up on the same
  spot and size, cut on the beat. Cut-outs with `rembg` or Apple Vision, alignment in Python.
- **Screen demo:** a real run of the software, zoomed to the action per beat, long waits sped up and
  marked "sped up", captions in the maker's own words.
- **A web page, game or 3D scene as a film:** don't screen record it. Drive its clock from a script and
  render frame by frame in headless Chrome, so nothing stutters. Average 10 or more instants per frame
  for real motion blur. Keep the subject large; join places with a rush of speed instead of a cut.
  Rendering in chunks: anything random or captured on entry must depend only on time, then compare
  the frames either side of every join.
- **Paid post for a brand on X:** their product is the hero and the user's own work only the use
  case. Read their brief and the paid posts already live, then show one real thing the product does,
  on its real screen, in 15 to 60 seconds, 16:9 with captions for muted autoplay. Have it ready
  before the launch window opens: these posts go out to the minute. Real results only, no invented
  stories. The user posts it, marked as paid.

## Gotchas

- Render the picture without sound, then put the final mix on with FFmpeg: an audio track encoded
  inside a browser render can land tens of milliseconds late.
- Phone footage often has a variable frame rate: conform it to a constant rate (the footage's own)
  before cutting, or cuts drift out of sync.
- iPhone HDR footage looks washed out once converted. Tone-map it to Rec.709 first (needs zscale,
  Setup by OS): `-vf zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`.
- The default Homebrew FFmpeg has no `subtitles`, `drawtext` or `zscale` filter. Check with
  `ffmpeg -h filter=subtitles` before relying on one.
- H.264 needs even width and height: scale with `scale=-2:1080`, never an odd size.
- Instagram and some sites serve VP9 or AV1; re-encode to H.264 before X or older players.
- Whisper invents words over music and long silences; cut speech on measured silences and check
  captions against the audio around each cut.
- Peel Listen 1 is English only. It keeps fillers (uh, eh), which helps cut the ums, and writes
  numbers as words: tidy both before burning captions in.
- AI music can drift off its own beat. Measure the beat grid across the whole take before cutting to it.
- Fonts with missing glyphs fall back silently. Check every script you show, with a system fallback.
- yt-dlp breaks when sites change: update it first (`brew upgrade yt-dlp`, `winget upgrade yt-dlp.yt-dlp`
  or `uv tool upgrade yt-dlp`). "Sign in to confirm you're not a bot" on YouTube needs the user's
  browser cookies (`--cookies-from-browser chrome`): ask first.
- ElevenLabs output on the free plan may not be used commercially; their paid plans include a
  commercial licence. Say so in the plan when a business film uses it.
- Motion graphics fade between scenes, so a hard-cut detector finds nothing: use `detect-adaptive`
  or contact sheets at 4 frames a second.

## Setup by OS

Install only after a yes and note each install in STUDIO.md. Check what exists first
(`ffmpeg -version`, `yt-dlp --version`, `uv --version`, `node --version`).

- **macOS** ([Homebrew](https://brew.sh)): `brew install ffmpeg yt-dlp whisper-cpp uv node`
  (yt-dlp brings Deno, which YouTube downloads need). For burned-in captions and HDR tone-mapping,
  also `brew install ffmpeg-full` and run it as `"$(brew --prefix ffmpeg-full)/bin/ffmpeg"`.
- **Windows** (winget): `winget install -e --id Gyan.FFmpeg`, then the same for `yt-dlp.yt-dlp`,
  `DenoLand.Deno`, `astral-sh.uv` and `OpenJS.NodeJS.LTS`. Open a new terminal afterwards.
- **Linux** (Debian or Ubuntu): `sudo apt install ffmpeg`, then
  `curl -LsSf https://astral.sh/uv/install.sh | sh`, `uv tool install "yt-dlp[default]"`,
  `curl -fsSL https://deno.land/install.sh | sh`, and Node 22 or newer from nodejs.org.

Python tools run through `uv`, each in its own throwaway environment, so versions never clash:
`uv run --with <package> python script.py`, or `uvx --from <package> <command>`.

**Peel Listen 1, English words with timings (any OS):** from inside `video-studio/`, run
`uv run --with sherpa-onnx --with soundfile --with huggingface_hub python <this skill's folder>/scripts/words.py ref.wav > ref.json`.
The first run downloads the 46 MB model into `models/peel-listen-1/`; after that it works offline. It
prints the shared shape.

**Whisper, words with timings (other languages):**

- macOS: download the model once (1.6 GB) into `video-studio/models/`:
  `curl -L -o ggml-large-v3-turbo.bin https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3-turbo.bin`.
  Then `whisper-cli -m <model> -f ref.wav -ml 1 -sow -oj -of ref` writes one word per segment to
  `ref.json` (times in milliseconds under `transcription[].offsets`); convert it to the shared shape.
- Windows and Linux (or any OS): faster-whisper. Save as `words.py` and run
  `uv run --with faster-whisper python words.py ref.wav > ref.json`:

  ```python
  import sys, json
  from faster_whisper import WhisperModel
  model = WhisperModel("large-v3-turbo", compute_type="int8")
  segments, _ = model.transcribe(sys.argv[1], word_timestamps=True)
  print(json.dumps([{"start": w.start, "end": w.end, "word": w.word}
                    for s in segments for w in s.words]))
  ```

**Keys for paid tools** go in the user's shell profile or a `.env` file they edit themselves:
`FAL_KEY`, `ELEVENLABS_API_KEY`, `MISTRAL_API_KEY`, `OPENROUTER_API_KEY`. treg
(`curl -fsSL https://treg.to/install.sh | sh`), monid (`npm install -g @monid-ai/cli`) and Composio
(`curl -fsSL https://composio.dev/install | sh`; on Windows use WSL) each need an account; ask first.
