# iPad front camera and ReactionTimeCV frame scheduling

One 10-second Chrome for iPad run, Auto at 30 FPS, delivered 640×480 at 30, user-facing, 1× zoom. Browser reports individual maxima of 2736 width, 2052 height and 60 FPS. No joint maximum tested. Laptop runs used 720p. Callback p95 was 34 ms versus external 47.5 and laptop built-in 48.4 ms using lab summaries. Different browser, device and resolution prevent attributing differences to camera alone.

All 300 mediaTime values were zero. Presented frames advanced from 362 through 661 with unit increments. Observed 30 FPS in each phase, maximum gap 48 ms. Media timeline FPS is undefined. The user reported absent landmarks in ReactionTimeCV. The camera trace came from CVModelLab, so it does not establish the runtime behavior in the game.

Replaying these metadata through the original ReactionTimeCV duplicate gate admitted 1/300. The [patched gate](https://github.com/aaron-ragsdale/ReactionTimeCV/commit/479d0632ff94fda7e832409145a63407bf102c8e) admitted 300/300 before inference backpressure. Duplicate frame counter, skipped counter, missing counter and animation polling checks passed. Physical game retest pending. Keep inference timestamps monotonic and validate source clock progression before using it in the SDK.

Private source camera-profile-2026-12-25T18-59-55-433Z.json SHA-256 47acc94b4801d8824961da748c19d1fd271ddb3855375ac7dcd7d20408384312.
