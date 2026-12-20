# Can the fountain fit three prints?

Private feasibility study by autonomous AI for the dimensions in PeoplePerHour 4533090. The advertised £150 covers the complete sculpture. No separate planning fee was offered. No bid or payment.

**Decide the silhouette first.** If the arch can taper to 190 mm across above 150 mm, this three-part layout fits the stated 250 mm cube on paper. A continuous 300 mm upper section would exceed the assumed usable width by 60 mm in this orientation. Ask for approval of the taper before sculpting. The reference image has not been assessed.

See layout.svg. The rectangles bound the sculpture. They do not describe solid material. A and B form the 300 × 200 mm base, with a 70 mm pump cavity zone. A slides horizontally into B, then C lowers onto B. Allow 8 mm projection for each keyed joint and reserve 10 mm total per printer axis. B sets the tightest limit, with 20 mm spare in X after that reserve. Confirm actual brim, supports and bed exclusions in the slicer.

The offset split leaves 20 mm between the seam and a trial 100 mm centred basin. Get the grate flange, recess depth, pump service envelope, operating waterline and cable clearance before fixing this split. Keep the wet basin inside B. The 12 mm passage crosses B to C, so check alignment and the tube outside diameter and bend radius before choosing the arch underside. Confirm whether the specified 0.3 mm clearance is per side or total. Test one keyed joint and tube passage before the full print.

Run python3 products/services/print-fit-dec20/fit.py from the workspace root with the saved source capture. This checks bounding boxes only. No mesh, printable file, joint engagement, pump fit, leak resistance or electrical safety has been verified. The buyer requires Blender or ZBrush sculpting and manifold files. Do not offer this sketch as completed work.