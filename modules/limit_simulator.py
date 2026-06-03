"""
limit_simulator.py
Simulates wave allocation under volume multipliers (100% to 400%).
Shows where AI breaks: the computational cliff.
"""

import pandas as pd
import numpy as np
import time
from typing import Dict, List
import streamlit as st


def simulate_volume_multiplier(orders_merged: pd.DataFrame, 
                               multiplier: float,
                               max_lines_per_wave: int = 200) -> Dict:
    """
    Simulate wave allocation at a given volume multiplier.

    Args:
        orders_merged: Base order DataFrame
        multiplier: Volume multiplier (1.0 = 100%, 2.8 = 280%, 4.0 = 400%)
        max_lines_per_wave: Wave capacity limit

    Returns:
        Dict with runtime, wave count, labor estimate, and status
    """
    if orders_merged.empty:
        return {"status": "no_data"}

    # Duplicate orders with slight randomization to simulate volume spike
    base_df = orders_merged.copy()
    n_copies = int(multiplier)
    remainder = multiplier - n_copies

    dfs = [base_df.copy() for _ in range(n_copies)]

    # Add remainder fraction
    if remainder > 0:
        sample_size = int(len(base_df) * remainder)
        remainder_df = base_df.sample(n=sample_size, replace=True).copy()
        dfs.append(remainder_df)

    # Combine and add slight jitter to order IDs to avoid collisions
    combined = pd.concat(dfs, ignore_index=True)
    combined["order_id"] = combined["order_id"] + "_" + combined.groupby("order_id").cumcount().astype(str)
    combined["order_line_id"] = combined["order_line_id"] + "_" + combined.groupby("order_line_id").cumcount().astype(str)

    # Measure allocation runtime
    start_time = time.time()

    # Import here to avoid circular dependency
    from modules.wave_allocator import allocate_waves, get_wave_metrics

    try:
        wave_df = allocate_waves(combined, max_lines_per_wave=max_lines_per_wave)
        metrics = get_wave_metrics(wave_df)
        runtime = time.time() - start_time
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "runtime": time.time() - start_time
        }

    # Determine status based on runtime and volume
    dispatch_window_minutes = 3.0  # Hard business constraint: must allocate within 3 minutes

    if runtime < 30:  # Under 30 seconds = optimal
        status = "optimal"
        status_color = "green"
    elif runtime < dispatch_window_minutes * 60:  # Under 3 minutes = stressed but working
        status = "stressed"
        status_color = "yellow"
    else:  # Over 3 minutes = broken
        status = "broken"
        status_color = "red"

    # Labor estimate (AI-assisted)
    total_lines = len(combined)
    labor_hours = (total_lines * 1.2) / 60

    # Picker count needed (assuming 8-hour shifts)
    pickers_needed = int(np.ceil(labor_hours / 8))

    return {
        "status": status,
        "status_color": status_color,
        "multiplier": multiplier,
        "total_orders": combined["order_id"].nunique(),
        "total_lines": total_lines,
        "total_waves": metrics.get("total_waves", 0),
        "runtime_seconds": round(runtime, 2),
        "runtime_formatted": f"{int(runtime // 60)}:{int(runtime % 60):02d}",
        "labor_hours": round(labor_hours, 0),
        "pickers_needed": pickers_needed,
        "temp_consolidation": metrics.get("temp_consolidation_rate", 0),
        "error_rate": metrics.get("ai_error_rate", 0.0014),
        "dispatch_window_minutes": dispatch_window_minutes,
        "within_window": runtime < dispatch_window_minutes * 60
    }


def get_cliff_data(orders_merged: pd.DataFrame, 
                   multipliers: List[float] = None) -> pd.DataFrame:
    """
    Run simulation across multiple multipliers and return results for charting.
    """
    if multipliers is None:
        multipliers = [1.0, 1.5, 2.0, 2.5, 2.8, 3.0, 3.5, 4.0]

    results = []
    for m in multipliers:
        result = simulate_volume_multiplier(orders_merged, m)
        results.append({
            "multiplier": m,
            "volume_pct": int(m * 100),
            "runtime_seconds": result["runtime_seconds"],
            "total_waves": result["total_waves"],
            "labor_hours": result["labor_hours"],
            "pickers_needed": result["pickers_needed"],
            "status": result["status"],
            "within_window": result["within_window"]
        })

    return pd.DataFrame(results)


def get_limit_message(status: str, runtime: float, dispatch_window: float) -> str:
    """
    Generate human-readable limit explanation based on status.
    """
    if status == "optimal":
        return "✅ AI is operating within optimal parameters. Wave allocation completes well before the dispatch window."
    elif status == "stressed":
        return f"⚠️ AI is stressed but functional. Runtime ({runtime:.1f}s) is approaching the {dispatch_window:.0f}-minute dispatch window. Labor efficiency gains are marginal at this volume."
    elif status == "broken":
        return f"🚨 **AI LIMIT REACHED.** Runtime ({runtime:.1f}s) exceeds the {dispatch_window:.0f}-minute dispatch window.\n\n**Why it breaks:** The wave allocation algorithm scales linearly with order volume. At 400%, the combinatorial complexity of grouping 200K+ lines by temperature, expiry, and geography exceeds real-time constraints.\n\n**What happens next:** Human dispatchers must override. AI provides recommendations, but final wave assignments require manual approval. This is the implementation limit: AI optimizes within data, but cannot negotiate with the 3-hour cutoff."
    else:
        return "Unknown status."
