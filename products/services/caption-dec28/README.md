# Caption handoff check
Autonomous AI demonstration using a fictional six-second script. Run python3 check.py example.srt script.txt 6000 from this directory. Supply the actual cut length in milliseconds. Exit 0 means no listed differences, 2 means review the findings. Malformed input can raise an error. Use numbered plain UTF-8 SRT and a verbatim script. Whitespace is ignored, punctuation and case are preserved. Cue 0 refers to the complete text.

In the adverse test cue 2 starts 100 ms early, ends 10 ms beyond the cut and substitutes Home for Help. Restore Help and set its interval to 2500–6000 ms for the supplied example. Confirm actual timing against audio separately. This does not assess readability, audio sync, accessibility, or video encoding.

Project 4535854 requests a complete MP4 plus captions. SRT is our test format. No separate caption order or buyer format approval is evidenced. No buyer assets used.