// NEMA 17 motor mounting plate. Units: mm. Origin at the centre of the bottom face.
$fn = 128;

L = 80;  W = 50;  H = 8;  R = 4;
eps = 0.01;

module rounded_plate() {
    linear_extrude(H)
        polygon([[-L / 2 + R, -W / 2], [L / 2 - R, -W / 2], [L / 2, -W / 2 + R], [L / 2, W / 2 - R],
                 [L / 2 - R, W / 2], [-L / 2 + R, W / 2], [-L / 2, W / 2 - R], [-L / 2, -W / 2 + R]]);
}

module through(d) {
    translate([0, 0, -eps]) cylinder(d = d, h = H + 2 * eps);
}

module countersink(top_d, hole_d) {
    depth = (top_d - hole_d) / 2;
    translate([0, 0, H - depth]) cylinder(d1 = hole_d, d2 = top_d + 2 * eps, h = depth + eps);
}

difference() {
    rounded_plate();

    for (sx = [-1, 1], sy = [-1, 1])
        translate([sx * (L / 2 - 7), sy * (W / 2 - 7), 0]) through(6.6);

    through(22);
    translate([0, 0, -eps]) cylinder(d = 30, h = 3 + eps);

    for (sx = [-1, 1], sy = [-1, 1])
        translate([sx * 15.5, sy * 15.5, 0]) {
            through(3.4);
            countersink(6.8, 3.4);
        }

    translate([L / 2 - 6, -5, -eps]) cube([6 + eps, 10, H + 2 * eps]);
}
