---
name: video-clip
description: Cut a clip from a video (a link yt-dlp can fetch, or a local file) to post, share or keep, encoded for its destination. Use when asked to cut, trim or clip part of a video.
---

# Video clip

1. **Probe the source.**
   - Link: `yt-dlp --print "%(title)s | %(width)sx%(height)s | %(duration_string)s" "<url>"`.
     JS-challenge or signature warnings mean yt-dlp is stale:
     `brew upgrade yt-dlp`.
   - Local file: `ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of compact <file>`.
2. **Find the range** when it's given as words or a topic. Done when you have
   the quote's exact words and times.
   - YouTube auto-captions time every word: `yt-dlp -q --skip-download --write-auto-subs --sub-langs ".*-orig" --sub-format json3 -o "<dir>/subs.%(ext)s" "<url>"`
     (more languages get HTTP 429). A word's time is its event's `tStartMs`
     plus its own `tOffsetMs`.
   - No captions, or a local file: Whisper (below) on the audio; a link's is
     `yt-dlp -f bestaudio -x --audio-format m4a`.
3. **Ask once** for what's still open: the destination (it sets the frame,
   the encode and the hand-off), the user's usual pick first; and the range,
   as 2-3 starts, each with its quote and length.
4. **Download with a margin**, ~10 s each side, so the edges can move without
   another download:
   `yt-dlp --download-sections "*7:03-7:56" --force-keyframes-at-cuts -f "bv*[height<=2160]+ba/b" --merge-output-format mkv -o "<dir>/clip.%(ext)s" "<url>"`.
   It re-encodes the video once (H.264, AC3 audio).
5. **Set the edges.** Any edge: contact-sheet it at `fps=2`, and stay clear of
   title cards, blurs and stray frames of the next shot.
   - **Speech**: run Whisper on the clip for the words at both edges; captions
     drop swearing, so tell the user of any they miss. Cut in a pause:
     `silencedetect=noise=-32dB:d=0.2`. Where speech runs on, cut at the
     quietest 20 ms:
     `ffmpeg -v error -ss A -to B -i clip.mkv -vn -af "asetnsamples=960,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null -`.
     Fade audio 0.02 s in, 0.1 s out.
   - **Music** rarely has a gap: end on the bar line.
     `ffmpeg -v error -i clip.mkv -vn -ac 1 -ar 22050 audio.wav`, then
     `uv run --no-project --with librosa python -I <this skill>/beats.py audio.wav START END`
     prints the beats in that window; downbeats are the strong onsets every
     4th beat. Cut ~0.05 s before one, fading out:
     `fade=t=out:st=END-0.5:d=0.5`, `afade=t=out:st=END-0.7:d=0.7`.
6. **Frame** a cropped destination.
   - Contact sheet, `tile` sized to the length, then Read it:
     `ffmpeg -v error -i clip.mkv -vf "fps=1,scale=480:-2,tile=5x4" -frames:v 1 sheet.jpg`.
     Brew's ffmpeg has no `drawtext`: tell frames apart by tile order.
   - List the shots:
     `ffmpeg -v error -i clip.mkv -an -vf "scale=480:-2,select='gt(scene,0.2)',metadata=print:file=-" -f null -`.
   - Give each shot the X that centres its subject and leaves corner logos and
     QR codes out: `crop=W:H:'if(lt(t,T1),X1,if(lt(t,T2),X2,X3))':0`, each T
     half a frame before the cut.
7. **Encode** to MP4, trimming with `-ss START -to END` before `-i`; filter
   times (`t`, `st`) then count from START. The shared flags:
   `-c:v libx264 -preset slow -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 48000 -movflags +faststart`,
   with `flags=lanczos,setsar=1` on the scale. Done when `ffprobe` (one input
   per call) shows the expected size and duration, and contact sheets look
   right: the whole output, and the frames either side of each cut.
8. **Hand off** with the quote and the destination's tips.

## Whisper

`uv run ~/Projects/video-transcribe/transcribe_mlx.py <audio or video> -o <dir>/words --words`
writes `words.words.tsv`: start, end, word. Turbo, seconds per clip;
`--language` when not Russian.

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
- A link with a final range and no fades: download exactly that range and
  remux, keeping the video stream:
  `-c:v copy -c:a aac -b:a 192k -movflags +faststart`.
- Otherwise encode at CRF 17.
