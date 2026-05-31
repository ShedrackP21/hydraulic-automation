# Hydraulic Automation Tool - DAWASA Kibamba Region

A Python-based hydraulic engineering automation tool designed to streamline pipeline network analysis, verify fluid velocity compliance against design standards, and compute friction head losses using both empiric and theoretical formulations.

---

## 1. Velocity Compliance Framework

Fluid velocity is dynamically computed from the volumetric flow rate and pipe geometry using the following engineering principle:

* **Velocity Formula:** v = Q / A = 4Q / (π * D²)

### Design Compliance Criteria:
* **Optimal Range:** 0.6 m/s to 2.5 m/s (Standard for clean water distribution networks).
* **Siltation Risk:** If velocity is less than 0.6 m/s (v < 0.6 m/s), a warning is triggered for potential sediment buildup.
* **Water Hammer Risk:** If velocity is greater than 2.5 m/s (v > 2.5 m/s), a warning is triggered for high kinetic energy and risk of structural damage.
---

## 2. Friction Head Loss Calculations (hf)

The automation tool computes energy losses across pipe networks through two core engineering methodologies:

### A. Hazen-Williams Formulation (Empirical)
Primarily applied for pressurized water distribution networks:

* **Formula:** hf = (10.67 * L * Q^1.852) / (C^1.852 * D^4.87)

**Where:**
* **hf** = Head loss due to friction (meters)
* **L** = Pipe length (meters)
* **Q** = Volumetric flow rate (m³/s)
* **C** = Hazen-Williams roughness coefficient (e.g., C=120 for GS, C=140 for HDPE)
* **D** = Inside pipe diameter (meters)

### B. Darcy-Weisbach Equation (Theoretical)
The mathematically rigorous formulation accounting for fluid density, velocity, and boundary layer friction:

* **Formula:** hf = f * (L / D) * (v² / 2g)

**Where:**
* **f** = Darcy friction factor
* **g** = Acceleration due to gravity (9.81 m/s²)
* **v** = Mean flow velocity (m/s)
---

## 3. Engineering Insights Summary

The tool evaluates the hydraulic performance delta between Galvanized Steel (GS) and High-Density Polyethylene (HDPE) pipelines under identical hydraulic loading profiles. By computing the percentage difference in head loss:

* **Efficiency Gain Formula:** Efficiency Gain = [(hf_GS - hf_HDPE) / hf_GS] * 100%

This mathematical validation assists engineering teams at utility districts in executing data-driven infrastructure optimization and selecting materials that minimize life-cycle pumping costs.
