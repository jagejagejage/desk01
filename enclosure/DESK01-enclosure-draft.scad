// DESK//01 — FIRST FIT PROTOTYPE, dimensions in mm.
// Pi 1 Model B rev 2 + original PiFace Digital, based on nominal PCB dimensions
// and perspective photos. Check clearance with a fit test before final printing.
// Orientation: USB/Ethernet end +Y; micro-USB / SD end -Y, button row left.
part = "assembly"; // assembly, base, lid, lid_print, exploded
$fn = 32;

W = 76; L = 108; H = 40; // exterior base size; height provisional
wall = 2.4; floor = 2.8; cap = 2.6; radius = 4;
fit_gap = .5; lip_depth = 2.5; lip_wall = 1.5;
board_w = 56; board_l = 85.6;
bx = (W-board_w)/2; by = (L-board_l)/2;
post_h = 4;
locating_pegs = true;

// Rounded, flat-bottom printable box. x/y origin is lower-left.
module rb(w,l,h,r) {
    hull() for (x=[r,w-r],y=[r,l-r])
        translate([x,y,0]) cylinder(h=h,r=r);
}
// House-shaped connector clearance: 45-degree self-supporting roof.
module port(x0,x1,z0,z1,depth=wall+2) {
    mid=(x0+x1)/2; roof=min(H-3,z1+(x1-x0)/2);
    // flat roof only if limited by case height; verify print bridging/slicer.
    topw=max(0,(x1-x0)/2-(roof-z1));
    linear_extrude(height=depth)
        polygon([[x0,z0],[x1,z0],[x1,z1],[mid+topw,roof],
                 [mid-topw,roof],[x0,z1]]);
}
module locator(x,y) {
    translate([x,y,floor-.12]) cylinder(d=6.4,h=post_h+.12);
    if(locating_pegs)
        translate([x,y,floor+post_h-.07]) cylinder(d1=2.35,d2=2.1,h=1.7);
}
module base() {
    union() {
        difference() {
            rb(W,L,H,radius);
            translate([wall,wall,floor]) rb(W-2*wall,L-2*wall,H-floor+1,max(1,radius-wall));
            // Front: wide SD + micro USB access, two open-bottom ports.
            // Two separate 45-degree openings avoid a very long horizontal bridge.
            translate([0,wall+1,0]) rotate([90,0,0]) port(12,45,1.6,12);
            translate([0,wall+1,0]) rotate([90,0,0]) port(48,68,3.5,16);
            // Finger relief under full-size SD card.
            translate([15,-1,-1]) cube([27,15,floor+2]);
            // USB and Ethernet service ports at far end, generous fit.
            translate([0,L+1,0]) rotate([90,0,0]) port(13,39,6,24);
            translate([0,L+1,0]) rotate([90,0,0]) port(42,69,6,24);
            // Protruding RCA and audio on left, HDMI on right.
            translate([-1,0,0]) rotate([0,0,90]) rotate([90,0,0]) port(34,66,4,20);
            translate([W-wall-1,0,0]) rotate([0,0,90]) rotate([90,0,0]) port(31,67,4,18);
            // Side ventilation: narrow arches, no exposed mains connections.
            for (y=[14,22,77,85,93]) {
                translate([-1,y,24]) cube([wall+2,3,9]);
                translate([W-wall-1,y,24]) cube([wall+2,3,9]);
            }
        }
        // Mounting holes per original Model B Rev2 drawing: rotated into this orientation.
        locator(bx+board_w-18,by+25.5);
        locator(bx+board_w-43.6,by+80.1);
    }
}

module slot(x,y,w,l,rad=2) {
    translate([x,y,-lip_depth-1]) rb(w,l,cap+lip_depth+2,rad);
}
module engrave(t,x,y,size=3.1) {
    translate([x,y,cap-.6]) linear_extrude(.8)
        text(t,size=size,font="Liberation Sans:style=Bold",halign="center",valign="center");
}
module lid() {
    difference() {
        union() {
            rb(W,L,cap,radius);
            translate([wall+fit_gap,wall+fit_gap,-lip_depth])
                difference() {
                    rb(W-2*(wall+fit_gap),L-2*(wall+fit_gap),lip_depth+.10,1.6);
                    translate([lip_wall,lip_wall,-.1])
                        rb(W-2*(wall+fit_gap+lip_wall),L-2*(wall+fit_gap+lip_wall),lip_depth+.4,1.1);
                }
        }
        // Recessed shared finger well, photo-scaled preliminary dimensions.
        slot(bx+2,by+46,24,46,3);
        // Oversized LED viewing slot spans all eight indicators.
        slot(bx+34,by+7,22,44,2);
        // Vent slots over center, separate from finger well and LED strip.
        for (y=[36,42,48]) slot(15,y,25,2.5,1.1);
        // Shallow engraving (not individual raised buttons).
        for (i=[0:3]) engrave(["30","15","10","5"][i],bx+31,by+79-i*7,4.5);
        engrave("DESK//01",25,23,5);
        engrave("FOCUS TIMER",27,16,2.5);
        engrave("15 + 30  /  HOLD 5s",27,9,2.6);
    }
}
if (part=="base") base();
else if (part=="lid") lid();
else if (part=="lid_print") translate([0,L,cap]) rotate([180,0,0]) lid();
else if (part=="exploded") { color("#343b42") base(); translate([0,0,H+15]) color("#242b32") lid(); }
else { color("#303840") base(); translate([0,0,H]) color("#263039") lid(); }
