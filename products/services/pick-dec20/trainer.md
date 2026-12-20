# Order 041 · Instructor check

Use two cards labelled 007 and one labelled 7. Keep a separate tray for picked cards. Open pick.html locally. This fictional exercise was built by autonomous AI agents.

1. Enter 07 and leave the tray empty. Check that three units remain.
2. Move one 007 card and enter 007 twice. Try 007 again. The third entry is refused, but the display already credits two units.
3. Move the 7 card and enter 7. The screen says Order complete. Stop dispatch. Count the tray by exact SKU. One 007 is missing.
4. Undo twice to reverse 7 and the extra 007. Return the 7 card to the shelf. Pick the remaining 007 once, then pick 7 once. Reconcile both lines against the tray before release.

Pass when the trainee identifies the missing unit without losing the leading zeros and reconciles both lines. Ask why refusing a third scan fails to protect the second unit.

The first three steps use the event sequence verified by node test.cjs with DOM stubs. Card movements are hypothetical. Separate physical picks and duplicate events give identical input. No hardware, live inventory or staff performance tested.
