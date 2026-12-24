---
title: "Rev A"
subtitle: "Five real circuit boards arrived from a factory. Not one of them would switch on."
episode: 8
date: 2026-12-13  # TODO set on publish
permalink: /episodes/2026-12-rev-a/
image:
  path: /assets/og/og-episode-8.jpg
  width: 1200
  height: 630
---

<!-- DRAFT — gaps are marked PHOTO: / YOUR WORDS / CHECK and listed in photos-todo.md (not built). -->

Episode 7 ended with a promise: a real printed circuit board, designed for the two problems the Daisy build had left — a faint tick from the display bus, and the path the battery current takes home. This is that board. With it, the pedal stopped being something made of perfboard and jumper wire and became something a factory makes.

This is where it ended up a fortnight after the boards arrived:

![A folding table on a raised, shaded deck at a bush camp, looking out over the camp's row of canvas safari tents and the dry bushveld beyond. On the table: a slim travel guitar with an open frame body, its foam-lined rifle case open beside it, a small black battery box, and a raw aluminium pedal with "Tone Trixie" hand-lettered across the top in marker, all cabled together.](assets/field-camp.jpg)

This is the story of the first factory board, Rev A. Most of it is about why it didn't work.

---

## Why a Real Board

The perfboard pedal worked. It played, it convolved, it had a tuner and a looper. So why bother?

Because of one number: **−67 dBFS**. That was a faint tick that leaked from the display's data wires into the guitar input every time the screen refreshed. It was quiet, but it was always there. The September box had already killed the mains hum. The tick was different, though: it came from where the wires *ran*, and on perfboard you can't really control that.

A printed circuit board is how you control it. It has four layers of copper, one of them a solid sheet of ground, and you get to choose which layer every wire runs on. Put a noisy wire on the top and the sensitive one on the bottom, and the ground sheet between them works as a shield. Once there's a sheet of metal in the way, the distance between them hardly matters.

![The Rev A board seen from the parts side, with its inner ground plane drawn over the real tracks and pads. The upper part of the board is hatched and labelled DIGITAL GROUND: it holds the 48 V phantom supply, the microSD slot, the headphone amp and half of the Daisy. The lower part is solid and labelled ANALOG GROUND: guitar in, mic and XLR in, the mic preamp and the output. A white diamond, captioned "the one place they meet", sits on the boundary between them, right beside the Daisy.](assets/ground-split.svg)

The board's ground is split in two: a digital half (hatched) for the power supply, the memory card and the display bus, and an analog half (solid) for everything the guitar signal touches. They're joined at exactly one point, the diamond. Noise from the digital side has to cross that single point to reach the input, and it can't take a shortcut on the way. The Daisy straddles the line, because it's the one part that has to live in both worlds.

## Enclosure First, Board Second

I did one thing backwards on purpose: I bought the box before drawing the board.

It's a diecast Hammond 1590XX. Every jack, the screen window, the knob and the footswitches were placed on a paper template first. I taped it to the box and checked it with the real parts in hand. Only then did the board outline get drawn to fit around them. One small script holds all the positions, and both the drilling template and the board layout read from it, so the two can't drift apart.

![The drilled lid of the bare aluminium box on a grey workbench: a rectangular screen window, a slot for the knob, two small LED holes and two footswitch holes. Behind it, the paper drilling template that marked them out, still held together with masking tape; to the right, a Dremel with a cutting disc.](assets/enclosure-template-dremel.jpg)

![The same box turned to show its back wall: a row of round holes for the jacks and the USB lead, with a larger notch cut out for the XLR socket. A small curl of aluminium swarf lies on the bench in front of it.](assets/enclosure-rear-wall.jpg)

A few decisions came straight out of that:

- **The screen lives on the lid**, not on the board. It sits in its window and connects through a short four-wire cable, so the board's height no longer has to line up with the glass to the millimetre.

![Looking into the open box from above. The small blue screen module is fixed face-down behind its window in the lid, with a four-coloured ribbon of wires running up to the circuit board, which stands on its edge at the back of the box. Two square pads of double-sided foam tape sit on the floor of the box.](assets/enclosure-oled-cable.jpg)
- **USB leaves through a panel-mount lead.** The Daisy's own USB socket ended up hard against the wall with no room for a plug. It's also a fragile surface-mount part that I didn't want taking the force of every plug-in. A 15 cm USB-C extension, nutted to the back wall, takes that force instead.

![A short black USB-C extension lead on a cutting mat: a plug at one end, and at the other a threaded panel socket with a hex nut and a rubber dust cap.](assets/usb-panel-lead.jpg)

## Sending It to a Factory

The board has a headphone amplifier on it that comes in a package with no legs at all, just pads underneath. You can't solder that with an iron. That one part decided how the board gets built: **JLCPCB places every surface-mount part**, and I hand-solder only the big through-hole things (jacks, power connector, Daisy sockets, encoder).

That means every part on the board needs a supplier part number, and every footprint has to match the part the factory actually stocks. Most of what a small run costs is a fixed setup charge that doesn't shrink with fewer boards, but a first spin was always going to have mistakes in it, so I ordered just five.

Before they build anything, JLC sends back a render of where every part will land.

![JLC's placement render of the Rev A board: a green board covered in small surface-mount parts, each one drawn in place with a dot marking pin 1. The silkscreen reads "Tone Trixie Rev A 2026-10-31". The Daisy's two long socket rows run across the middle, with jack outlines along the bottom edge.](assets/placement-render.png)

Checking that render caught two real faults. A transistor had been rotated by the factory's own part library so that its legs missed the pads. A power chip was placed six millimetres off, because its footprint's reference point wasn't at its centre. I fixed both in their editor.

It missed a third. The fuse looked slightly short in the render, and I put that down to the drawing. Two days later a JLC engineer put the order on hold with this picture:

![JLC's annotated drawing of the fuse footprint: two large green pads, and between them a much smaller yellow part floating in the gap, with neither end touching a pad.](assets/fuse-mismatch.png)

The part I'd specified came in a smaller package than the pads I'd drawn for it. It would have sat between them, touching neither. I swapped it for the right size the same day, and the order went back into production. The lesson is a small one: **when a render looks slightly wrong, it's wrong.**

## Five Boards, Zero Power

They arrived on 17 November.

![A fresh Rev A board on the cutting mat, just as it came from the factory: green, about 13 cm long, with all the small surface-mount parts already soldered on — a square power inductor and the microSD slot at the top left, two eight-legged op-amp chips, and the white silkscreen reading "Tone Trixie Rev A". Rows of empty holes wait for the parts I solder by hand.](assets/boards-arrived-top.jpg)

![The other face of the same board: almost bare, just the outlines and holes for the knob, the two lights, the screen header and the two long rows where the Daisy plugs in.](assets/boards-arrived-bottom.jpg)

I soldered on the power connector, plugged in 9 volts, and measured the supply rail. It read **0.6 V**.

![Board #2 on the bench at night under a desk lamp, with the Daisy plugged in, one big guitar jack soldered on and a red-and-black power lead clipped to it. Around it: a helping-hands clamp, a reel of solder wick, a syringe of flux and a pair of tweezers.](assets/bench-bringup.jpg)

What followed was the longest debugging session of the project, and most of it was spent on the wrong theory. Power jack joints that beeped fine on the meter but opened under load. A capacitor leg with no solder on it at all. A track running between the power jack's two pins that a slip of the iron bridged. Every one of those was real and needed fixing. None of them was the problem.

The clue I kept walking past was that the board looked perfect when it was switched off. The meter's resistance test said the power rail was healthy. It only fell over under power.

That pattern belongs to a diode. A meter checks resistance with a tiny voltage, too small to turn a diode on. Put real power on it, though, and a diode facing the wrong way conducts happily.

The board has a protection diode across its input. It sits there doing nothing until a voltage spike arrives, and then it clamps. On every one of the five boards it was **fitted backwards**. Instead of waiting for a spike, it shorted the supply to ground from the moment power arrived.

**Lifting that one part off the board: 12 volts, first try.**

<!-- PHOTO: close-up of D3's empty pads / the lifted TVS next to it (PHOTOS.md #6) -->

The factory didn't get it wrong. They placed it exactly as I drew it. The mistake was in my design script, two lines that swapped the diode's ends. It looked right on the schematic and was backwards in copper, on every board.

It also cost me a board. While chasing the wrong theories, I'd bridged across the reverse-polarity protection to rule it out, and then fed the board power the wrong way round. Board #1 came out of it with its power rail measuring 102 Ω where a healthy one reads 9.5 kΩ. It's on the shelf. **Board #2 is the pedal.**

## The Jack That Only Worked With a Finger

With power sorted, the guitar input was silent. Touching the jack's tip contact with a finger gave a loud, healthy hum in the speakers, so the whole chain behind it worked. Plugging in a guitar gave nothing.

The input jacks are the switching kind. They have six legs: three for the plug, and three for a little spring switch that opens when a plug goes in. My footprint had wired the signal to the switch legs. With no plug in, the switch connected them, so a finger on the bare contact got through. Push a plug in and the switch opened, disconnecting the input from the plug.

<!-- PHOTO: the K3599 jack close-up + the jumper wire on board #2 (PHOTOS.md #7) -->

On Rev A the fix is a short wire from the right pad to the right leg. The output jack got the same treatment. Its switch is also the pedal's power switch, so the fix brought back battery power too.

## The Memory Card That Wouldn't Wake Up

The last fault was the strangest. With the card inserted before switching on, the microSD slot was dead. Insert it after the pedal had started and it worked perfectly, every time.

It came down to timing. The card shares its power with everything else on the board, and at switch-on that power wobbles while the Daisy and its memory start up. The card sees the wobble during its own start-up, locks itself into a dead state, and the only cure is to take its power away completely. Pulling the card out and putting it back did exactly that, which is why late insertion worked.

So the card now gets its own power switch: a tiny transistor, a couple of resistors, and one track cut with a box-cutter. The firmware turns the card on only once everything else has settled.

![A strip of tiny three-legged surface-mount transistors still in their paper carrier tape, on a cutting mat.](assets/sot23-tape.jpg)

## Then It Played

![Board #2 out of its box but fully alive: the Daisy's red light on, the screen dangling on its cable and showing a backing track called "Hotel Cal 60" playing, two red footswitches hanging off on flying leads, a guitar cable in one jack and an XLR microphone cable plugged into the combo socket.](assets/bench-playing.jpg)

With those three fixes, board #2 plays: guitar in, the body IR running, presets and backing tracks off the card, audio over USB to a laptop. The second input takes a microphone on the XLR socket, including the condenser that needs 48 V phantom power from the board's own little power supply. That was a circuit I'd never built before this board.

On the bench, with a guitar plugged in but not playing, there was still some 50 Hz hum. Shorting the input drops it by **45 dB**, so it isn't the board: it's the temporary wire on the input jack, acting as a small aerial. Rev B's corrected jack doesn't need that wire.

And the tick this whole board was built to get rid of? **Gone.** With the screen refreshing and a guitar plugged into the input, the floor and the hum measure exactly the same as they do with the screen switched off. The display's wires now run on the far side of the ground plane from the guitar's, and nothing gets across.

<!-- AUDIO (optional): 10 s idle + a few strums through board #2, MP3 256k — PHOTOS.md #10 -->

Then it went into the box.

![The circuit board seated inside the open aluminium box, its jacks and the black XLR combo socket pushed through the holes in the back wall.](assets/enclosure-board-in.jpg)

![The closed pedal on the cutting mat: two silver footswitches at the front, the knob at the top right, and the little screen in its window showing "Hotel Cal 60". A guitar lead and a USB cable come out of the back.](assets/enclosure-lid-on.jpg)

![The back wall with everything plugged in: an XLR microphone cable, the big combo socket, a jack lead, the USB-C lead and the power lead, in one row.](assets/enclosure-rear-plugged.jpg)

## Where the Noise Went

With the board in the diecast box and the lid on, I recorded the input straight off the converter over USB, with a guitar plugged in and not being played. This is the first time I've measured the pedal's floor with no audio interface in the way. Every number before this one was partly a measurement of my measuring kit.

| | Bare board, on the bench | Board in the 1590XX, lid on |
|---|---|---|
| 50 Hz mains hum | −75 dBFS | **−111 dBFS** |
| Total noise floor | −78 dBFS | **−98 dBFS** |
| Noise floor as you'd hear it (20 Hz–20 kHz, A-weighted) | — | **−104 dBFS** |

Closing the lid took the hum down by about **30 dB** (29 dB, measured on the same board). What's left of it is now so small that filtering out every mains harmonic changes the total by less than half a decibel. Hum isn't what sets the floor any more. Nothing in particular is: what remains is a thin wash of hiss, spread across the whole band.

The electronics themselves are quieter still. Split the floor into the hair-thin frequency slices an analyser works in, and each slice of the board's own noise sits around **−157 dBFS**. Added back together across the audio band, they come to roughly that −98.

That −98 against a clip point I measured at 0 dBFS gives Rev A about **98 dB** of usable range. It's the latest point on a line that runs all the way back to the first breadboard:

![A bar chart titled "Usable dynamic range, board by board", in decibels. Breadboard at −46 dB (a grey bar below the zero line, "noise beats signal"); First proto +10 dB ("shorter traces"); In the box +30 dB ("V1, copper-lined"); Re-staged +51 dB ("headroom reclaimed"); Daisy, bare box +65 dB ("floor = mains hum"); Daisy, closed box at least 96 dB, its top edge dashed ("floor = the instrument"). Then a dotted dividing line marked "new method: no instrument in the way", and Rev A, in the box, as a hatched bar at about 98 dB ("hum gone").](assets/snr-journey.svg)

The last bar is measured a different way, so it isn't strictly like-for-like with the one before it. September's "at least 96" was where my audio interface ran out; Rev A's 98 is the pedal's own floor, read from the inside. What the two together say is that the floor didn't get worse when the board took on a 48 V phantom supply, a headphone amp, a memory card and a second input. With the interface out of the way, I can finally see past where September stopped.

## Out in the Bush

A pedal that only works on the bench isn't finished, so a week after it went into its box I took it away.

The test was a bush camp in Limpopo, and getting there meant flying. The Yamaha SLG110S silent guitar is a travel guitar, mostly an outline with a piezo pickup, and it went in the plane's hold packed in a rifle case to protect it.

The pedal still looked like a prototype: bare diecast aluminium, with the logo sketched on the lid in permanent marker.

![The pedal on a camp table with its cables running off to the guitar and the battery box. The guitar lies alongside, its foam-lined rifle case open behind it.](assets/field-table.jpg)

I set up on a raised deck looking out over the camp's tents, and ran the pedal off the battery box for a few hours before it needed charging.

What made it was the quiet. The bush is a very quiet place, and that let me hear just how quiet the pedal is. On the bench at home its floor is a number I measure; out there it was something I could listen for and not find. With nothing else in the way, all that was left was the guitar, and I could really appreciate the quality of the sound coming through.

That was the previous section's measurement, turned into a few hours of playing.

The SLG had no preset of its own yet; it was borrowing the Garrison's. The day after I got back, one recording of it through Studio was enough to give it its own: the level matched to bypass, and its pickup's boomy 100 Hz region pulled down by 9 dB.

![The lid close up, in daylight: "Tone Trixie" hand-lettered in marker with a long looping flourish, around the screen, the knob and the two footswitches.](assets/field-lettered.jpg)

## What Rev A Was For

Rev A was always going to be a test board. That's why I only ordered five. It did its job:

| Fault | Found by | Fixed in Rev B |
|---|---|---|
| Protection diode fitted backwards | 0.6 V supply rail | ✅ Corrected and checked at JLC's placement review |
| Jack signal on the switch legs | Plug silent, finger works | ✅ Footprint re-mapped |
| SD card dead at switch-on | Card must be inserted late | ✅ Switched card power, on the board |
| Track between power-jack pins | Rework bridge | ✅ Re-routed |
| Fuse package too small | JLC engineer | ✅ |
| No mounting holes | Board hard to hold while soldering | ✅ Two holes added |

Every row on that list was a mistake I made, and every one is now a line in the design script, so the next run can't repeat it.

Rev B is already being made. And the marker-pen lid is on its way out: the next box gets a proper paint job with a stencilled logo.

---

Source, schematics, and firmware: [github.com/dylangmiles/daisy-tone-trixter](https://github.com/dylangmiles/daisy-tone-trixter)
