import math
def calculate_hazen_williams_loss(length, flow_rate, c_factor, diameter):
    """
    Calculates Head Loss (hf) using the Hazen-Williams formula.
    Formula: hf = (10.67 * L * Q**1.852) / (C**1.852 * D**4.87)
    """
    try:
        if any(val <= 0 for val in [length, flow_rate, c_factor, diameter]):
            return 0.0
        hf = (10.67 * length * (flow_rate ** 1.852)) / ((c_factor ** 1.852) * (diameter ** 4.87))
        return round(hf, 4)
    except ZeroDivisionError:
        return 0.0

def calculate_darcy_weisbach_loss(friction_factor, length, flow_rate, diameter):
    """
    Calculates Head Loss (hf) using the Darcy-Weisbach equation.
    Dynamically computes flow velocity (v = Q / A) from volumetric flow rate.
    Formula: hf = f * (L/D) * (v**2 / 2g)
    """
    gravity = 9.81
    try:
        if any(val <= 0 for val in [friction_factor, length, flow_rate, diameter]):
            return 0.0
        area = (math.pi * (diameter ** 2)) / 4
        velocity = flow_rate / area
        hf = friction_factor * (length / diameter) * ((velocity ** 2) / (2 * gravity))
        return round(hf, 4)
    except Exception:
        return 0.0

def check_velocity_compliance(flow_rate, diameter):
    """
    Evaluates whether the flow velocity meets standard hydraulic design criteria
    (Optimal range: 0.6 m/s to 2.5 m/s for clean water distribution).
    """
    area = (math.pi * (diameter ** 2)) / 4
    velocity = flow_rate / area

    if velocity < 0.6:
        return round(velocity, 2), "WARNING: Velocity too low (Siltation risk)."
    elif velocity > 2.5:
        return round(velocity, 2), "WARNING: Velocity too high (Water hammer risk)."
    else:
        return round(velocity, 2), "COMPLIANT: Optimal flow velocity."

if __name__ == "__main__":
    print("=========================================================")
    print("   DAWASA KIBAMBA REGION - HYDRAULIC AUTOMATION TOOL     ")
    print("=========================================================")

    # Standard inputs for a 3/4 inch meter uplifting standpipe
    L = 0.8  # Pipe length in meters
    Q = 0.0005  # Flow rate in m3/s (approx. 30 Liters/min)
    D = 0.019  # Inside diameter in meters (3/4 inch)

    # 1. Flow Velocity Verification
    velocity, status = check_velocity_compliance(Q, D)
    print(f"Flow Velocity : {velocity} m/s | Status: {status}")

    # 2. Friction Loss Computations (Hazen-Williams)
    gs_hw = calculate_hazen_williams_loss(L, Q, 120, D)  # GS Pipe (C=120)
    hdpe_hw = calculate_hazen_williams_loss(L, Q, 140, D)  # HDPE Pipe (C=140)

    print("\n--- HYDRAULIC PERFORMANCE SUMMARY (HAZEN-WILLIAMS) ---")
    print(f"Galvanized Steel (GS) Pipe Loss  : {gs_hw} meters")
    print(f"High-Density Polyethylene (HDPE) : {hdpe_hw} meters")

    # 3. Friction Loss Computations (Darcy-Weisbach)
    gs_dw = calculate_darcy_weisbach_loss(0.03, L, Q, D)  # GS Friction factor
    hdpe_dw = calculate_darcy_weisbach_loss(0.018, L, Q, D)  # HDPE Friction factor

    print("\n--- HYDRAULIC PERFORMANCE SUMMARY (DARCY-WEISBACH) ---")
    print(f"Galvanized Steel (GS) Pipe Loss  : {gs_dw} meters")
    print(f"High-Density Polyethylene (HDPE) : {hdpe_dw} meters")

    # 4. Engineering Decision Insight
    efficiency_gain = round(((gs_hw - hdpe_hw) / gs_hw) * 100, 2) if gs_hw > 0 else 0
    print("\n[ENGINEERING DECISION]:")
    print(f"HDPE reduces friction-induced energy loss by {efficiency_gain}% compared to GS.")
    print("=========================================================")
