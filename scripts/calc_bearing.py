#!/usr/bin/env python3
"""
Calculate bearing and 八宮 direction from home to target location.

Usage:
    python calc_bearing.py <home_lat> <home_lon> <target_lat> <target_lon>

Example (啟德沐寧街8號 to 彩虹站):
    python calc_bearing.py 22.3289827 114.2004348 22.3348908 114.2089891
    # Output: 方位角 53.3°, 艮八宮（東北）, 距離 1.10 km
"""
import sys
import math

# Standard 八宮 angle ranges (center-based, 45° per palace)
# North (坎) centered at 0°, each palace spans 45°
EIGHT_PALACES = [
    (337.5, 360.0, "坎一宮", "北"),
    (0.0,    22.5, "坎一宮", "北"),
    (22.5,   67.5, "艮八宮", "東北"),
    (67.5,  112.5, "震三宮", "東"),
    (112.5, 157.5, "巽四宮", "東南"),
    (157.5, 202.5, "離九宮", "南"),
    (202.5, 247.5, "坤二宮", "西南"),
    (247.5, 292.5, "兌七宮", "西"),
    (292.5, 337.5, "乾六宮", "西北"),
]


def calc_bearing(lat1, lon1, lat2, lon2):
    """Calculate initial bearing (0°=North, clockwise) from point 1 to point 2."""
    lat1_r, lat2_r = math.radians(lat1), math.radians(lat2)
    dlon_r = math.radians(lon2 - lon1)
    x = math.sin(dlon_r) * math.cos(lat2_r)
    y = (math.cos(lat1_r) * math.sin(lat2_r)
         - math.sin(lat1_r) * math.cos(lat2_r) * math.cos(dlon_r))
    return (math.degrees(math.atan2(x, y)) + 360) % 360


def calc_distance_km(lat1, lon1, lat2, lon2):
    """Calculate distance in km using Haversine formula."""
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2) ** 2
         + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2))
         * math.sin(dlon / 2) ** 2)
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def get_palace(bearing):
    """Map bearing angle to 八宮 palace name and direction."""
    for low, high, palace, direction in EIGHT_PALACES:
        if low <= bearing < high:
            return palace, direction
    return "坎一宮", "北"


def main():
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(1)

    lat1, lon1, lat2, lon2 = map(float, sys.argv[1:5])
    bearing = calc_bearing(lat1, lon1, lat2, lon2)
    distance = calc_distance_km(lat1, lon1, lat2, lon2)
    palace, direction = get_palace(bearing)

    print(f"方位角: {bearing:.1f}°")
    print(f"距離: {distance:.2f} km")
    print(f"八宮: {palace}（{direction}）")
    print()
    print("八宮角度對照表（標準45°劃分）:")
    print("  坎一宮（北）    : 337.5° - 22.5°   (中心 0°/360°)")
    print("  艮八宮（東北）  : 22.5°  - 67.5°   (中心 45°)")
    print("  震三宮（東）    : 67.5°  - 112.5°  (中心 90°)")
    print("  巽四宮（東南）  : 112.5° - 157.5°  (中心 135°)")
    print("  離九宮（南）    : 157.5° - 202.5°  (中心 180°)")
    print("  坤二宮（西南）  : 202.5° - 247.5°  (中心 225°)")
    print("  兌七宮（西）    : 247.5° - 292.5°  (中心 270°)")
    print("  乾六宮（西北）  : 292.5° - 337.5°  (中心 315°)")


if __name__ == "__main__":
    main()
