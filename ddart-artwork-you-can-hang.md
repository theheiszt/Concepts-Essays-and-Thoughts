# DDART, a piece of digital art you can hang on the wall

There’s a little display on my workbench that measures 128 pixels across. That’s enough room for a lighthouse, a stretch of dark water and a beam of light that sweeps across the screen in five frames. Imagine giving that piece to somebody. They plug it in, put it on a shelf and watch the light go around.

Now imagine the marketplace where they bought it closes tomorrow. What happens when they plug it in the next morning?

My answer is that the lighthouse should still be running.

That’s the idea behind **DDART — Decentralized Digital Art Render Token**. I want to build an alternative to the way digital art is commonly collected through NFTs. The part I care about most is the physical output. The artist should be able to decide how the work looks, how it moves and what sort of object it becomes in somebody else’s space.

The lighthouse is a design example. The studio software exists today. The connected frame, blockchain verification and audience counter described here are proposals for where I want to take it.

## Would you still want it if you could never sell it?

That’s the question I’d ask before buying an NFT. If the whole sales pitch falls apart the minute you take away the next buyer, what exactly am I paying for?

I want artists to make money. Somebody had to draw that lighthouse, work out how the light hits the water and get the timing right in five frames. I can see myself paying for that work. Where I call bullshit is when somebody takes a picture, puts a number on it and tries to sell me the idea that the number going up is what makes the picture worth owning.

You can already put digital art associated with an NFT on a screen in your home. What bothers me is how easy it is to finish the purchase while the artwork itself is still sitting in a browser tab. I want the artist to have a say in what happens after you close that tab.

Picture the lighthouse on a shelf by the front door. You come home late, drop your keys in the bowl and catch the beam sweeping across the water. After a while you barely notice it. Then one night the shelf goes dark and the first thing you do is check the plug. That’s a pretty good indication of what the piece is worth to you.

I can imagine that little lighthouse becoming valuable. Say you bought it at a local show while the artist was still experimenting with five frames on a tiny screen. Years later, people recognize that sweep of light in everything they make. Suddenly somebody wants the early piece you’ve had by your front door all this time.

When an artist dies, we know they won’t make another piece. That can matter to collectors, especially if people already want the work. But the artist could have sold the last lighthouse in a signed edition of ten while they were still in their twenties. I’d like to see them get paid for it while they’re here to enjoy it.

With digital art, anyone with the files can make the light go around on another screen. What I’d want DDART to help me show is that the artist issued my copy as number three of those ten, and that I’ve had it since that first show. Whether anybody else cares enough to pay more for it is up to them.

DDART could fall into the same trap if I built it around resale prices. So here’s a design decision I’d make early. Give the artwork the whole screen. Put the edition history behind a button or a QR code on the back. If a friend asks who made it, you can show them the artist, the edition and the record of how it got to you. If nobody ever asks, the light still goes around.

## What I want to replace

A common NFT standard, [ERC-721](https://eips.ethereum.org/EIPS/eip-721), defines how software can identify a token, check which address holds it and transfer it. Its optional metadata extension lets an application look up a description of what the token represents. That leaves room for a wide range of designs, including artwork stored on a blockchain.

What that standard leaves open is the part I’d want to settle before handing somebody the lighthouse. Where are the five frames? How long does each one stay on screen? Can the owner move the piece to another display? What happens when the electronics wear out?

I want DDART to replace the experience of collecting a token and then figuring out how to present the artwork. The collector should receive a working piece, a portable copy of the material needed to render it and a way to check it against the artist’s published edition.

If an implementation uses an NFT to track transfers, it still uses an NFT under the hood. The difference I’m proposing is in what the artist delivers and what the collector can keep using independently.

## Start with the display

For a first prototype, I’d pair an ESP32 with a 128 × 128 ST7735 colour display. The controller would store all five frames locally, show each for half a second and repeat the sequence every two and a half seconds. Wi-Fi could be unavailable for a week and the light would keep sweeping across the water.

The size constraint makes the design tangible. At two bytes per pixel in RGB565, one frame needs 32,768 bytes. Five uncompressed frames occupy 163,840 bytes, or **160 KiB**, before any program code, timing information or metadata. That gives us a concrete storage budget for the artwork.

There’s an artistic decision hidden in that calculation. Converting a full-colour master to a small screen can change the shades in the water. An artist might spend an hour adjusting three colours so the beam reads clearly at arm’s length. I’d want the artist to approve that exact display version and preserve it alongside the master. A future owner should be able to reproduce the result without guessing how the colours were converted.

## What can the frame verify?

Suppose somebody opens the enclosure and replaces one frame so a second light appears on the horizon. The picture still looks convincing. How would the owner know it had changed?

The artist could publish an edition record containing a digital fingerprint of the approved display files, their order, their timing and the intended display format. The device could calculate a fingerprint from the files it actually uses and compare the result with that record. A connected frame could repeat the check over Wi-Fi at startup, after an update and periodically while on display.

I’d keep three questions separate on the device.

| Question | Evidence the frame would need |
|---|---|
| Does this copy match the published edition? | A local check against the approved fingerprint and playback instructions |
| When was the public record last checked? | The time and result of the last successful network check |
| Who currently holds this edition? | The latest confirmed transfer record, if the edition supports transfers |

If the router goes down, the frame could report **Local copy matches · Last online check yesterday**. An unavailable network tells us nothing about whether a file changed. A mismatch deserves its own warning. A QR code on the back could let a visitor open the public edition record without interrupting the animation.

Even a successful match has limits. It establishes agreement with a particular record. A copied file can match perfectly. The collector still needs a credible connection between the artist and the identity that published the record. The check also says nothing about a damaged screen that displays the wrong colours.

## What if the artwork could tell you how often it was seen?

Put the same lighthouse in a gallery. An online listing might tell the artist how many people opened a page. I’m interested in a different question. How often did someone stop in front of the actual piece?

A camera-equipped ESP32 could be tested as an optional counter. One experiment would define a viewing session as a continuous period when somebody is present in a marked viewing area for at least three seconds. The counter would wait for the area to clear before starting another session. That avoids counting one person hundreds of times simply because the camera processes hundreds of frames.

The choice of counting rule matters. Three friends arriving together could register as one session. A person returning after lunch could register twice. Someone waiting for a bus outside a gallery window might trigger the detector without ever looking at the art. Calling the result “unique viewers” would promise more than we measured.

I’d start with a visible, opt-in gallery installation, a camera indicator and a physical off switch. The design goal would be to process frames on the device, discard images immediately and keep only aggregate counts. I’d keep audience data off the public blockchain and leave the camera out of ordinary home displays by default.

Before publishing a number, I’d compare the counter against a manual tally using the same rule under different lighting and crowd conditions. If it consistently misses groups or counts reflections, the artist should know that. The most useful result might be a modest observation like “more people stopped after we moved the piece closer to eye level.”

## The frame should be replaceable

If the display fails ten years from now, I’d like the collector to be able to replace it the same way they might replace damaged glass in a picture frame. The edition history should survive the repair. The protocol would need a way to authorize replacement hardware, retire an old device association and preserve the artist-approved rendering.

That also forces an honest distinction between a copy of the pixels, possession of a physical object and control of an edition record. Those can move independently. A sale should spell out which of them changes hands and what permissions the artist is offering.

## What exists today

The first working part is [Py Pix DNA Studio](https://github.com/theheiszt/DDART-Decentralized-Digital-Art-Render-Token), a local Python art editor and rendering engine. Its project format preserves full-resolution artwork and layers. Its [Pixel DNA specification](https://github.com/theheiszt/DDART-Decentralized-Digital-Art-Render-Token/blob/main/PIXEL_DNA_SPEC.md) describes an exact fingerprint of the full canvas pixel data and a smaller grid made by averaging blocks of pixels. The grid gives a compact visual summary. It cannot recreate the original image.

The [project test report](https://github.com/theheiszt/DDART-Decentralized-Digital-Art-Render-Token/blob/main/TEST_REPORT.md) records 26 passing tests, including checks for repeatable fingerprints, encoding and decoding, and detection of corrupted data. Those results cover the studio milestone. They leave the proposed hardware, network checks, transfer rules and camera accuracy to be demonstrated separately.

The first test I’d run on a finished frame is simple. Disconnect the router, unplug the frame and turn it back on. The lighthouse should begin again at the intended speed. Then reconnect the network and watch the verification status update without the animation missing a beat.

The harder test comes a few years later. If the frame breaks and the artwork has no resale value, would somebody still go to the trouble of fixing it? That’s the kind of digital art I want to make.
