# Plate controls

Run `./tests/run.sh all <directory>` from the task root. Each directory below contains the full single-file tree.

| Directory | Expected result |
| --- | --- |
| `solution` | All cases pass |
| `starter` | `visible/body` fails because the plate has no bore |
| `controls/counterbore-top` | All visible cases pass. `hidden/counterbore` fails because the counterbore is cut into the top face |
| `controls/sharp-corners` | All visible cases pass. `hidden/corners` fails because the corners are not rounded |
| `controls/chamfered-corners` | All visible cases pass. `hidden/corners` and `hidden/volume` fail because the corners have 4 mm chamfers instead of 4 mm radii |
| `controls/holes-inset-to-edge` | All visible cases pass. `hidden/mounting-holes` fails because the 7 mm inset is measured to the hole edge instead of the centre |
| `controls/countersink-bottom` | All visible cases pass. `hidden/motor-holes` fails because the countersinks open on the bottom face |
| `controls/motor-holes-on-axes` | All visible cases pass. `hidden/motor-holes` fails because the four holes sit on the x and y axes instead of at the square's corners |
| `controls/notch-on-minus-x` | All visible cases pass. `hidden/cable-notch` fails because the notch is on the −x edge |
