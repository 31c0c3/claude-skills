---
name: video-clip
description: Cut a clip from a video (a link yt-dlp can fetch, or a local file) to post, share or keep, encoded for its destination. Use when asked to cut, trim or clip part of a video.
---

# Video clip

Tools: `yt-dlp`, `ffmpeg`, `ffprobe` (Homebrew).

1. **Destination**: unstated, ask, Instagram square first; it sets the
   frame, the encode and the hand-off.
2. **Probe the source.**
   - Link (any site yt-dlp supports): `yt-dlp --print "%(title)s | %(width)sx%(height)s | %(duration_string)s" "<url>"`.
     Quote the URL: zsh globs the `?`. JS-challenge or signature warnings
     mean yt-dlp is stale: `brew upgrade yt-dlp`.
   - Local file: `ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of compact <file>`.
3. **Get the range.**
   - Given as words or a topic: YouTube's auto-captions time every word.
     `yt-dlp -q --skip-download --write-auto-subs --sub-langs ".*-orig" --sub-format json3 -o "<dir>/subs.%(ext)s" "<url>"`
     (more languages get HTTP 429); a word's time is its event's `tStartMs`
     plus its own `tOffsetMs`. Offer 2-3 starts, each with its quote and
     length, in one ask with the destination.
   - Link: `yt-dlp --download-sections "*7:13-7:46" --force-keyframes-at-cuts -f "bv*[height<=2160]+ba/b" --merge-output-format mkv -o "<dir>/clip.%(ext)s" "<url>"`.
     The forced keyframes re-encode the video once (H.264, AC3 audio). When
     the end may move, download to the end (`*7:13-inf`) and cut locally:
     one download covers every retry.
   - Local file: trim in the encode with `-ss START -to END` before `-i`.
4. **Contact sheet** before any crop or cut, then Read it:
   `ffmpeg -v error -i clip.mkv -vf "fps=1/5,scale=480:-2,tile=4x2" -frames:v 1 sheet.jpg`.
   Track where the subject sits; preview a crop by putting `crop=W:H:X:0`
   before `scale`. Brew's ffmpeg has no `drawtext`: tell frames apart by
   tile order.
   Several camera angles: a crop X per shot. List the cuts with
   `-vf "scale=480:-2,select='gt(scene,0.2)',showinfo" -f null -`, switch X
   half a frame early, `crop=W:H:'if(lt(t,T1),X1,if(lt(t,T2),X2,X3))':0`, and
   check the frames either side of each cut in the output.
5. **Cut speech in a pause**: captions run ~0.1 s off and miss words. Find
   pauses with `silencedetect=noise=-32dB:d=0.2`; where speech runs on, take
   the quietest 20 ms by `astats` RMS. Fade audio 0.02 s in, 0.1 s out.
   Then check the words at both edges, captions drop swearing:
   `uv run ~/Projects/video-transcribe/transcribe_mlx.py <audio> -o <dir>/words --words`
   (turbo; `--language` when not Russian). Tell the user of any the captions
   miss.
6. **End on the bar line** when the cut lands in music or the end is "after
   X happens":
   - Contact-sheet the tail at `fps=1`: find where the action ends and any
     title card or blur after it; end before those.
   - Music rarely has a gap. `ffmpeg -v error -i clip.mkv -vn -ac 1 -ar 22050 audio.wav`,
     then `uv run --no-project --with librosa python -I <this skill>/beats.py audio.wav START END`
     prints beats with onset strength in that window. Downbeats are the
     strong onsets every 4th beat.
   - Cut ~0.05 s before a downbeat, fading out (times relative to the clip):
     `fade=t=out:st=END-0.5:d=0.5` and `afade=t=out:st=END-0.7:d=0.7`.
7. **Encode** to MP4 per destination. The shared flags:
   `-c:v libx264 -preset slow -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 48000 -movflags +faststart`,
   with `flags=lanczos,setsar=1` on the scale. Done when `ffprobe` (one
   input per call) shows the expected size and duration, and a contact sheet
   of the output looks right.
8. **Hand off** with the destination's tips.

## Destinations

**Instagram** (Reel), CRF 17:
- Square 1080×1080, bare: `crop=ih:ih:X:0`. The user's usual pick: IG
  letterboxes it in the Reel and the text goes on the bands in IG.
- Vertical 1080×1920: `crop=ih*9/16:ih:X:0`.
- A 9:16 canvas with the square padded in, only on request.
- Tips: IG Settings → Data usage and media quality → Upload at highest
  quality; on the phone the file is in Files → iCloud Drive → Downloads; in
  the Reel editor, pinch a square back out if IG zooms it to fill.

**Telegram**, CRF 20: source aspect, capped at 1080p:
`scale=-2:'min(1080,ih)'`. Tip: turn compression off when sending, so
Telegram keeps the quality.

**Keep** (for the user), source aspect and resolution:
- A link download with no fades: remux, keeping the video stream:
  `-c:v copy -c:a aac -b:a 192k -movflags +faststart`.
- Otherwise encode at CRF 17.
