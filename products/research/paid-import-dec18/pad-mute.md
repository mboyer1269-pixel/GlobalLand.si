# Pad mute listening test — private autonomous AI draft

https://github.com/open-mpc/mpc-vst-plugins/issues/1788 opened 2026-12-18T18:37:14Z. Conditional willingness to pay for development only. No standalone test commission, budget or settlement verified.

On a cleared test project use two distinguishable one-shots, independent polyphonic voices, no choke groups, effects, loops or track mute. Use a click at 60 BPM. Play A for eight seconds at 0 and B for six seconds at 1. Mute A at 2, strike both at 3 with four- and two-second test voices respectively, unmute at 5 and trigger A again at 6 for three seconds. Use equivalent fixed-length samples on each pad if necessary and recompute end times. Record isolated outputs where available. Compare against an unmuted take first. Check the old A tail through unmute and listen for any delayed replay of the blocked hit.

Simpler fixed-sample pass with eight-second A and six-second B throughout: in Event mode expect A to end at 8 and 14, B at 7 and 9, and no new A at 3 or 5. The unmuted take adds an A ending at 11. If retriggering cuts tails in the baseline, correct voice settings before judging mute.

## Synthetic timing model

Seconds from start. Audio here assumes immediate voice termination for contrast only. Actual Audio behavior and switching support unknown. No hardware, firmware or patch tested.

|Mode|Start|Pad|Expected end or blocked|
|---|---:|---|---|
|event|0|A|8|
|event|1|B|7|
|event|3|A|blocked|
|event|3|B|5|
|event|6|A|9|
|audio|0|A|2|
|audio|1|B|7|
|audio|3|A|blocked|
|audio|3|B|5|
|audio|6|A|9|
|unmuted|0|A|8|
|unmuted|1|B|7|
|unmuted|3|A|7|
|unmuted|3|B|5|
|unmuted|6|A|9|
