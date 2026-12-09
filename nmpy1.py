# Fuzzy Logic for Car Braking System

def fuzzify_speed(speed):
    """Fuzzy sets for speed (km/h)"""
    slow = max(0, min(1, (50 - speed) / 30))        # Full slow at <=20, zero at >=50
    medium = max(0, min((speed - 30) / 20, (80 - speed) / 30))  # Peak at ~55
    fast = max(0, min(1, (speed - 60) / 40))        # Zero below 60, full fast >=100
    return slow, medium, fast

def fuzzify_distance(distance):
    """Fuzzy sets for distance (m)"""
    near = max(0, min(1, (30 - distance) / 20))      # Full near at <=10m, zero at >=30m
    medium = max(0, min((distance - 10) / 20, (60 - distance) / 30))  # Peak ~30-40m
    far = max(0, min(1, (distance - 40) / 20))       # Zero below 40, full far >=60
    return near, medium, far

def defuzzify_brake_force(light, medium, hard):
    """Defuzzify brake force using weighted average"""
    # Representative numerical values for brake force levels
    light_val = 30
    medium_val = 60
    hard_val = 90
    numerator = light*light_val + medium*medium_val + hard*hard_val
    denominator = light + medium + hard
    return numerator / denominator if denominator != 0 else 0

def apply_rules(speed_levels, distance_levels):
    slow, medium_speed, fast = speed_levels
    near, medium_dist, far = distance_levels

    # Rule evaluations (min operator for AND)
    rule1 = min(slow, far)            # Light brake
    rule2 = min(medium_speed, medium_dist)  # Medium brake
    rule3 = min(fast, near)           # Hard brake
    rule4 = min(fast, medium_dist)    # Medium brake
    rule5 = min(medium_speed, near)   # Hard brake

    # Aggregate brake force memberships by max of rules that lead to same output
    light = rule1
    medium = max(rule2, rule4)
    hard = max(rule3, rule5)

    return light, medium, hard

# Example usage:
speed_input = 70    # km/h
distance_input = 20 # meters

speed_levels = fuzzify_speed(speed_input)
distance_levels = fuzzify_distance(distance_input)
brake_levels = apply_rules(speed_levels, distance_levels)
crisp_brake_force = defuzzify_brake_force(*brake_levels)

print(f"Speed Levels (Slow, Medium, Fast): {speed_levels}")
print(f"Distance Levels (Near, Medium, Far): {distance_levels}")
print(f"Brake Force Levels (Light, Medium, Hard): {brake_levels}")
print(f"Calculated Brake Force (0-100 scale): {crisp_brake_force:.2f}")
