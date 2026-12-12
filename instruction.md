# NEMA 17 motor mounting plate

Model the plate below in `starter/part.scad` with OpenSCAD. All dimensions are in millimetres. Place the origin at the centre of the bottom face, with +z up and the plate's 80 mm side along x.

1. The base is an 80 × 50 × 8 plate from z = 0 to z = 8. Its four vertical corner edges are rounded with a 4 mm radius.
2. Four Ø6.6 mounting holes go through the plate. Their centres are 7 mm from each adjacent outer edge.
3. A Ø22 bore goes through the plate at the origin's x-y position. It has a Ø30 counterbore, 3 deep, cut into the bottom face.
4. Four Ø3.4 motor holes go through the plate at the corners of a 31 mm square centred on the bore, with sides parallel to the plate edges. Each is countersunk from the top face with a 90° included angle to Ø6.8 at the top face.
5. A rectangular cable notch goes through the full thickness on the +x edge. It is 10 wide in y, centred on y = 0, and 6 deep in x from that edge.

The part must be one closed, manifold solid. Approximate every circle with at least 64 segments. The verifier renders the file with OpenSCAD and checks the solid's geometry. Its volume must be within 0.5 % of the exact value.

Submit the model in the specified file. Run `./tests/run.sh visible ./starter` from the task root.
