# Reference

The plate is a 2D rounded rectangle, `offset(r = 4)` of a 72 × 42 rectangle, extruded 8 mm, so the corner arcs are true 4 mm radii. Every cutter extends slightly past the faces it opens, which keeps the boolean result manifold. The mounting-hole centres sit at ±(40 − 7, 25 − 7). The counterbore is cut upward from z = 0 because it is on the bottom face. Each countersink is a cone from Ø3.4 to Ø6.8 whose depth equals the change in radius, 1.7 mm, which gives the 90° included angle. It opens at the top face. The motor holes sit at (±15.5, ±15.5), the corners of the 31 mm square. The notch is cut on the +x edge only. The exact volume is 25 921.3 mm³. Nine through-holes give the solid genus 9.

From the task root run `./tests/run.sh all ./solution`. This example's replacement directory contains the complete single-file candidate tree.
