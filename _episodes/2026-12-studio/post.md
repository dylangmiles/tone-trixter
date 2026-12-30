---
title: "Studio"
description: "Tone Trixie Studio: a desktop app that shows what the Tone Trixie guitar pedal does to a piezo signal, and builds an IR that makes the pickup sound like a mic."
subtitle: "A pedal you tune by ear, through a knob and a screen the size of a stamp, needed a bigger window."
episode: 9
date: 2026-12-30
permalink: /episodes/2026-12-studio/
image:
  path: /assets/og/og-episode-9.jpg
  width: 1200
  height: 630
---


Every preset on the pedal used to be tuned the same way: play a bit, turn the knob, squint at a screen the size of a postage stamp, play again, and try to remember what it sounded like a minute ago. It works, but it's slow, and it hides the most useful thing of all: what the pedal is actually *doing* to the sound.

So alongside the board in [Episode 8]({{ '/episodes/2026-12-rev-a/' | relative_url }}), I built a desktop app. It plugs into the pedal over the same USB cable that already carries audio, and it shows the sound coming in, the sound going out, and the difference between them, live, while I play.

![Tone Trixie Studio on a Mac during a recording session, still wearing its old name, Tone Trixter Studio, in the title bar. The big panel on the left is a spectrum from 20 Hz to 20 kHz, banded into regions labelled sub, boom, body, mud, mids, presence and air, with traces for the guitar pickup and a microphone. Below it, a recorded take is drawn as a waveform with a short section picked out for looping. Down the right-hand side, the pedal's settings for the current preset, slg110s: input level, the body IR, five EQ sliders with the low shelf at −9 dB, and the saturation settings with a small S-shaped curve.](assets/studio-mic-match.jpg)

## One Name

A new app was also the moment to stop using two names. Until now the pedal was **Tone Trixie** and the project around it was **Tone Trixter**, which looked like a typo for each other and sent anyone searching for the project to a 1990s rock band. So from here on there's one name: the pedal is **Tone Trixie**, and the app is **Tone Trixie Studio**. The older name hangs on in a few web addresses and in the screenshots below, which were taken before the rename.

## One Cable, Two Jobs

The pedal already showed up on a computer as a USB audio device, for recording. For Studio, I gave that one cable two jobs.

The first is **audio, split into its parts**. Instead of just the finished sound, the pedal sends the raw pickup signal before any processing (*dry*), the processed signal (*wet*), and the final mix, all at once. With the second input in use, the microphone comes along too.

The second job is a **control line**. Every setting on the pedal can be read and changed by typed commands, the same ones I'd been using from a terminal for months. Studio sends them for you, so moving a slider on the screen moves the setting on the pedal.

Before drawing a single button, I checked the one thing the whole idea depended on: did the dry and wet channels really arrive as two different signals? A tiny test program opened the pedal, read all four channels, and compared them. The two copies of the mix matched exactly, and dry and wet didn't. The idea held.

That was on 10 November. The same afternoon, the first version drew its first picture:

![The first version of Studio: a plain black window with a dotted green line wandering across it, labelled "WET/DRY (measured transfer)", and a flat yellow line along the bottom with a few small spikes. The status pill in the corner reads "Tone Trixie · streaming · DRY −92 / WET −78 dBFS".](assets/studio-first-light.jpg)

It isn't much to look at, and nothing was playing, so the dotted line is mostly noise. But that dotted line is the idea the whole app is built on.

## Seeing What the Pedal Does

An ordinary EQ plugin draws the curve its settings *should* produce. Studio does something a plugin can't: it measures the wet sound against the dry sound while you play and draws the **actual** difference. That's the dotted line. When it sits on top of the EQ curve, the pedal is doing exactly what the settings say. When it doesn't, something else in the chain is shaping the sound too: the body IR, the compressor, the saturation.

![Studio a few days later, tuning the Tanglewood slide preset. The EQ is now a smooth golden curve with three round handles on it, labelled LO, MID and HI, that can be dragged with the mouse; the MID handle pulls a deep notch near 300 Hz. Behind it, the dry and wet spectra are drawn as filled shapes, and the dotted measured-difference line runs across the top. The right-hand panel lists the preset's settings as sliders.](assets/studio-eq-nodes.jpg)

The EQ grew handles you can drag. The frequency axis got plain-English bands, so "cut the mud" points at somewhere on the screen. There's an overlay that marks a played note's harmonics, and a **Solo** button that boosts one narrow band so you can hear what lives there.

Here's a real use. Through the pickup, my Walden honks on G3, the note at 196 Hz: it jumps out louder than everything around it. In the clip below, the loop is playing and the EQ starts flat. I pull the **MID** handle down onto 196 Hz and narrow it, then pull a second handle, **MID2**, down onto 588 Hz, three times higher, where the note's third harmonic sits. Then I switch the EQ off for a few seconds and back on, so you can hear the honk come back and go away again.

<video controls preload="none" playsinline width="1280" height="482" poster="assets/studio-eq-honk-poster.jpg" style="width:100%;height:auto" aria-label="About thirty seconds of Studio taming a honky G3 note on the Walden guitar while a loop plays. The note detector reads G3 at 196 Hz. The MID handle is dragged down into a narrow notch at 196 Hz, then the MID2 handle into a second notch at 588 Hz, and the matching peaks in the spectrum drop. The EQ is then switched off, the settings panel greys out and the peaks return, and it is switched back on.">
  <source src="assets/studio-eq-honk.mp4" type="video/mp4">
  <a href="assets/studio-eq-honk.mp4">Watch the clip (MP4, 32 seconds, with sound)</a>
</video>

*Taming the Walden's G3 honk: a narrow cut at 196 Hz (**MID**), a second at 588 Hz (**MID2**), then the EQ off and on again to compare.*

The other effects each got their own picture, and the rule for which picture was simple: a control goes on the graph that matches what it does.

- **The compressor** acts on loudness over time, so it lives on a scrolling waveform of the pluck. The threshold is a horizontal bar you drag up and down, attack and release are markers along the decay, and the part of the note that's being squeezed is drawn in a different style, so you can see exactly what the compressor catches.
- **The saturation** acts on loudness *instant by instant*, so it lives on an S-shaped curve. You drag along the curve to choose how hard it's driven, and small bars underneath show the harmonics it adds.

That second picture taught me something. Saturation doesn't just add harmonics on top of the notes; it **fills in the gaps between them**. On the spectrum, the wet trace rises most in the valleys between harmonics. At first that looked like a bug. It's actually what saturation is meant to do: it makes the sound denser.

## Record Once, Replay Forever

Tuning by playing has a flaw: you never play the same phrase the same way twice, so you're never quite comparing like with like.

So Studio records. A take saves the dry pickup signal, and Studio can send it **back into the pedal** over the same USB cable, as if I were playing it again (*reamping*). Change a setting, replay the same take, and the only thing that's different is the setting. Pick out a short section of the waveform and it loops.

<video controls preload="none" playsinline width="1280" height="482" poster="assets/studio-record-take-poster.jpg" style="width:100%;height:auto" aria-label="Fifteen seconds of Studio recording a take of the Walden guitar: Capture is clicked and the take's waveform builds along the strip underneath while the spectrum follows the playing, then Stop is clicked and the finished thirteen-second take loads into the strip.">
  <source src="assets/studio-record-take.mp4" type="video/mp4">
  <a href="assets/studio-record-take.mp4">Watch the clip (MP4, 15 seconds)</a>
</video>

*Recording a take of the Walden. Press Capture and play: the take builds along the bottom while the spectrum follows the playing. Press Stop and the take is ready to replay.*

While it records, Studio also saves every frame of the display. Drag along the take afterwards and the whole view, spectrum and compressor and saturation included, jumps back to exactly that moment.

<video controls preload="none" playsinline width="1280" height="482" poster="assets/studio-scrub-poster.jpg" style="width:100%;height:auto" aria-label="About eighteen seconds of the playhead being dragged back and forth along a recorded take of the Walden guitar, with Hear scrub on, so you hear the take at the playhead as it moves. As it moves from note to note, the spectrum, the saturation curve and the compressor view all redraw to show that exact moment of the take.">
  <source src="assets/studio-scrub.mp4" type="video/mp4">
  <a href="assets/studio-scrub.mp4">Watch the clip (MP4, 18 seconds, with sound)</a>
</video>

*Scrubbing through the take with **Hear scrub** on. Wherever the playhead lands, you hear that moment and the display, compressor and saturation included, shows it as it was recorded.*

## Making the Pickup Sound Like a Microphone

The whole project started from one question: can a cheap piezo pickup sound like a good microphone? Until now, the answer was a body IR captured offline, with scripts, over an afternoon. Studio turns that into a button.

The recipe is simple to say. Play with the guitar going into the first input and a microphone in front of it going into the second, both recorded at once. The difference between them, averaged over the whole take, is exactly what the pickup is missing. Turn that difference into a filter, play the raw pickup through it, and you should get something close to the microphone.

**Compute match IR** does that in one click. Then you can flip between the pickup through the new IR, the pedal's current sound, and the real microphone, all matched in level, without the pedal even being plugged in. The first time I tried it, the pickup through the match IR sounded remarkably like the mic.

<video controls preload="none" playsinline width="1280" height="482" poster="assets/studio-mic-match-ab-poster.jpg" style="width:100%;height:auto" aria-label="About twenty-five seconds of Studio playing the same four-second loop of the Walden guitar, twice through for each playback source chosen in the clip toolbar: DRY, then CH A DRY + New IR, then Mic. The spectrum shows the matching trace for each one. A large label at the top names what you are hearing: 1 of 3, raw piezo pickup; 2 of 3, pickup plus match IR; 3 of 3, real microphone.">
  <source src="assets/studio-mic-match-ab.mp4" type="video/mp4">
  <a href="assets/studio-mic-match-ab.mp4">Watch the clip (MP4, 25 seconds, with sound)</a>
</video>

*The Walden, recorded on 30 December: the same four-second loop, played twice each as the raw pickup (**DRY**), through the new match IR (**CH A DRY + New IR**), and as the real microphone (**Mic**). The levels are matched, so only the tone changes. Headphones help.*

The first match IR to go onto the pedal for real was the Garrison's, on 27 November. I kept the old preset alongside it and compared the two by ear. Both sounded great, and the match won.

One thing caught me out. The first match IRs added about 21 milliseconds of delay, far more than the pedal's own 3. The filter's peak sat in the middle of its 2048 points instead of at the start. That's a normal way to build a filter, but in a live pedal you feel it. Reshaping it so the energy comes first (*minimum phase*) kept the sound identical and brought the delay back to zero.

This is also how the travel guitar in [Episode 8]({{ '/episodes/2026-12-rev-a/' | relative_url }}) got its own preset the day after the bush trip: one recording, and Studio pointed at what to change. In the screenshot at the top, that's the −9 dB on the low shelf.

## Saving to the Card

The pedal keeps its presets and IRs on a microSD card. Getting a new preset onto it used to mean pulling the card out and copying files by hand.

Now there's one **Sync** button. The pedal restarts as a USB drive, the Mac mounts its card, Studio copies across what changed, and when the card is ejected the pedal restarts itself and comes back on the same preset it was playing. Nothing is written to the card until I press that button, so experimenting is always safe.

## The Hard Part Was the Audio

The part that took longest wasn't any of the pictures. It was getting the sound through Studio smoothly enough to play along to for an hour.

Every so often, the Mac stops reading from the pedal for a few hundredths of a second, then grabs everything at once. Studio's first way of catching up was to drop one sample in every 128 until it was back on time: hundreds of tiny jumps a second, for seconds at a stretch. That was the occasional stutter I could hear. Now it catches up by playing very slightly fast (less than half a percent) until it's back on time, which you can't hear.

A second, rarer glitch was stranger: the Mac was restarting the pedal's audio whenever an internal USB counter rolled over, but only while the pedal sent its audio as two separate streams. Sending it as one fixed it. The pedal's Studio mode now sends five channels at 24 bits (the guitar and the mic, each dry and wet, plus the mix) as a single stream, with the replay going back the other way.

## What's Next

Studio is about six weeks old and more than two hundred changes in. Next on the list:

- **Automatic EQ fitting** against the microphone, so the match IR handles the body and a few EQ moves tidy up the rest.
- **Blind A/B**, so I can't tell which setting I'm hearing until after I've picked.
- **Ear training**: solo a band, snapped to the harmonics of the note being played, to learn what each region of a guitar actually sounds like.

---

Pedal firmware and schematics: [github.com/dylangmiles/daisy-tone-trixter](https://github.com/dylangmiles/daisy-tone-trixter)
