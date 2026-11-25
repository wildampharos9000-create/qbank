import math
# 582: option A 3050 m/min in fpm; 483 12000 fpm in m/min
print("582: 3050 m/min = %.0f fpm (option A matches ~10,000 fpm)" % (3050/0.3048))
print("582/483: 12000 fpm = %.0f m/min (not offered among 582 options)" % (12000*0.3048))
# 560: theoretical minimum spur pinion teeth, 20 deg, rack (no undercut)
phi = math.radians(20)
print("560: 2/sin^2(20) = %.2f teeth (spur, rack mesh); 16 is below it" % (2/math.sin(phi)**2))
# 412: back/front cone element is perpendicular to pitch-cone element; its angle to the plane of rotation
# equals the pitch angle (90 - (90 - gamma)) for any pitch angle gamma
for g in (15, 30, 45, 60):
    print("412: pitch angle %d deg -> angle of perpendicular element to plane of rotation %d deg" % (g, 90-(90-g)))
