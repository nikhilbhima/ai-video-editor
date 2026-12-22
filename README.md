# AI Video Editor

<a href="https://github.com/nikhilbhima/ai-video-editing-skills/blob/main/examples/README.md"><img src="media/reel.webp" width="100%" alt="Moments from films made with this workflow: a product launch, a UI story, a hype trailer, a match cut, a 3D world and a starter pack"></a>

One skill file that turns your coding agent into a video editor.

You are the director: you bring the brief, the references, your taste and your brand. The agent
does the edit on your own computer, checks every cut before you see it, and remembers your taste
for the next video.

Works with any agent that can run commands on your computer and reads
[Agent Skills](https://agentskills.io): Claude Code, Codex, Grok Build, Gemini CLI, Antigravity,
GitHub Copilot, OpenCode, Mistral Vibe, Kimi, Qwen Code, Goose, Amp and more.

## Install

```
npx skills add nikhilbhima/ai-video-editor -g
```

Or copy the [`skills/ai-video-editing`](skills/ai-video-editing) folder into your skills folder by
hand:

- **Claude Code:** `~/.claude/skills/ai-video-editing/`
- **Codex, Grok Build, Gemini CLI, Antigravity, Copilot, OpenCode, Mistral Vibe, Kimi, Qwen Code,
  Goose, Amp, Kilo Code:** `~/.agents/skills/ai-video-editing/`
- **Cline:** `~/.cline/skills/ai-video-editing/`

Agents don't always pick a skill on their own, so call it by name the first time
(`/ai-video-editing` in most agents, `$ai-video-editing` in Codex) and add one line to your
project's `AGENTS.md` (or `CLAUDE.md`):

```
For any video work, read and follow the ai-video-editing skill first.
```

No terminal agent yet? [Codex](https://developers.openai.com/codex) works on a free ChatGPT
account, and [Antigravity CLI](https://antigravity.google) and
[Mistral Vibe](https://mistral.ai/products/vibe) have free plans. Chat apps (ChatGPT, claude.ai)
can help plan a video but can't edit files on your computer.

## Use it

Open your agent in any folder and say what you want, in your own words:

> make a 30 second launch video for my app, for X

> cut three vertical clips from this podcast, the best moments, with captions

> here's a reel I love, make mine in the same style

> turn last night's event photos into a 40 second recap

The first time, it sets up your studio: it checks your computer, asks about the videos you love
and your brand, and installs the free tools once you say yes.

## Examples

<a href="https://github.com/nikhilbhima/ai-video-editor/releases/download/examples/voice-app-launch.mp4"><img src="media/voice-app-launch.webp" width="100%" alt="Eight seconds from a launch film: a dark keyboard lights up orange as someone speaks, and the spoken line lands in a chat window as a clean sentence"></a>

A launch film for a Mac voice app: 42 seconds, 1920 x 1080, 30 fps, made for the top of a website.
[Watch it with sound](https://github.com/nikhilbhima/ai-video-editor/releases/download/examples/voice-app-launch.mp4).

- **Pace:** 120 BPM, with the drop at 6 seconds and the big moves placed on the beat. The cut before
  this one felt slow, so the still moments were measured and brought down from 13.6 seconds to 6.2.
- **Picture:** a 3D keyboard made in Blender, and the apps rebuilt and animated in Remotion.
- **Sound:** ElevenLabs music, Mistral voices and Stable Audio 3 effects, mixed to -14 LUFS.
- **Check:** rendered twice and compared frame by frame, which is how you find a glitch that lasts one
  frame.

<a href="https://github.com/nikhilbhima/ai-video-editor/releases/download/examples/pelican-remembers-it-can-fly.mp4"><img src="media/pelican-bicycle.webp" width="100%" alt="Eight seconds from the film: a pelican on a green bicycle rides a road above pink clouds, looks up at a flock flying past, and opens its own wings"></a>

How far can a pelican ride a bicycle? 81 seconds, 1920 x 1080, 60 fps, one take with no cuts. Do not
miss the end.
[Watch it with sound](https://github.com/nikhilbhima/ai-video-editor/releases/download/examples/pelican-remembers-it-can-fly.mp4).

- **Picture:** all code. The pelican, the bicycle and every world are a three.js web page, rendered
  frame by frame with real motion blur. No Blender, no AI video, no stock footage.
- **Sound:** an original score, written as notes and played with free recordings of real orchestra
  instruments. One pedal stroke is one beat.
- **The ending:** the bass waits on one note while everything above it grows, two beats go almost
  silent, and the music comes back to the key it started in as the wings open.
- **Try it:** the skill now has this method, with a small script that plays the notes you write.

## What it does

1. **Brief:** what the video is, for whom, how long, where it plays.
2. **References:** studies the videos you love, frame by frame, with the cuts, the words and the
   music measured, and says in plain words what makes each one work.
3. **Plan:** pitches two or three ideas, then shows the beats second by second and one tool per
   job, free unless paid shows on screen, with what it costs and why. Nothing is built until you
   say yes.
4. **Build:** music first and the picture cut to it, or the words first for talks and interviews.
5. **Check:** contact sheets, every cut at full size, phone-size text, loudness, sync, your brand
   and every fact, before you see it.
6. **Notes:** turns each note into an exact fix and changes only what you asked.
7. **Learns:** writes what worked and your taste into your studio folder, so the next video
   starts smarter.

It never posts anything for you, never spends money without a yes, and never asks you to paste a
key into the chat.

## Your studio

The agent forgets everything between sessions, so the skill keeps its memory in a folder you own:

```
video-studio/
  STUDIO.md       your computer, tools, budget, where you post
  TASTE.md        videos you love and hate, and every taste note you give
  LEARNINGS.md    what worked, what broke, and the fix
  brand/          your logo, colours, fonts, guidelines and product screens
  references/     the videos you study, and what makes each work
  projects/       one folder per video
```

Bring your brand guidelines and logo files, or let it draft a brand kit from your website for you
to approve.

## For professional editors

It works to your standards, not a template's: it conforms to your footage's frame rate (25 and 50
fps included), applies your camera's LUT to log footage, tone-maps iPhone HDR to Rec.709, cuts
from 540p proxies on long or 4K jobs, fades every audio edit and ducks music under speech, keeps
text inside each platform's safe zone, and delivers a ProRes master, an `.srt` and a timeline you
can open in Premiere, Resolve or Final Cut.

## What it costs

Free by default. FFmpeg, yt-dlp, Whisper, Python, HyperFrames and free music, sound and footage
libraries cover most videos at no cost. Paid tools are optional and only used after you approve
the cost:

- [fal](https://fal.ai) for image, video, music and upscaling models on one key
- [ElevenLabs](https://elevenlabs.io), [fish.audio](https://fish.audio) or
  [Mistral](https://mistral.ai) for music, voices and transcripts
- [treg](https://treg.to) and [monid](https://monid.ai) for searching X, YouTube, TikTok,
  Instagram and more without an account per tool
- [Composio](https://composio.dev) to pull files from Google Drive or hand cuts to Slack
- [Cache Anything](https://cacheanything.com) for your saved references

## Why a terminal agent and not a chat app?

A chat app can talk about your video. A terminal agent opens your files, runs the tools and edits
the video on your computer. That is the whole difference.

## Licence

MIT. Not affiliated with any tool it mentions.
