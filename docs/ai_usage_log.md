# AI Usage Log — Flu Season Survival Dashboard

**Project:** Smart Warehouse Sorting & Dispatch System (Case 1)
**Course:** SDC MSc Innovation Management — Digital Innovation
**Built with:** Kimi AI (Claude Code / Kimi K2.6)
**Date:** June 2026

---

## What We Built

A Streamlit dashboard that demonstrates AI-powered wave allocation for a pharmaceutical logistics warehouse during flu season peak. The system shows:
1. The crisis (manual sorting chaos)
2. The AI rescue (optimized wave allocation)
3. The limit (where AI breaks under extreme volume)

---

## How We Used Kimi AI

### 1. Data Architecture & Loading
**What Kimi did:**
- Parsed the 8-table CSV schema provided by the professor
- Designed `data_loader.py` with validation, caching, and merging logic
- Suggested column types and date parsing strategies

**Example prompt we used:**
> "Write a Python function that loads 8 CSVs from a folder, validates columns, merges orders + order_lines, and returns a clean DataFrame. Use pandas, handle missing values, cache with @st.cache_data."

**What we added:**
- Business context (pharma-specific fields like `storage_temperature`, `quality_status`)
- Crisis metrics calculation (labor hours, error rates, fragmentation scores)

---

### 2. Wave Allocation Algorithm
**What Kimi did:**
- Designed the core scoring function (temperature + expiry + ABC class + priority)
- Implemented the grouping logic (warehouse → temp zone → score → wave chunks)
- Built metric calculations (consolidation rate, cold priority, labor estimates)

**Example prompt we used:**
> "Write a Python function that takes orders and assigns a wave_id based on: (1) temperature zone priority, (2) expiry urgency (FEFO), (3) geographic cluster. Return a DataFrame with wave assignments."

**What we added:**
- Pharma business rules (cold/frozen must be first in wave, FEFO compliance)
- Realistic labor estimates (2 min manual → 1.2 min AI-assisted per line)
- Error rate modeling (0.35% manual → 0.14% AI with verification)

---

### 3. Dashboard UI & Visualization
**What Kimi did:**
- Generated all Streamlit components (tabs, metric cards, buttons, sliders)
- Created Plotly charts (bar, area, histogram, scatter)
- Wrote custom CSS for modern pharma styling

**Example prompt we used:**
> "Create a Streamlit app with three tabs: 'Crisis', 'AI Rescue', 'The Limit'. Add a sidebar for dataset selection. Style it modern with custom CSS. Use metric cards, progress bars, and Plotly charts."

**What we added:**
- Narrative arc (the 8-minute demo script)
- Color psychology (red = danger, blue = AI, green = success)
- Emergency manual mode button (for dramatic effect)

---

### 4. Limit Simulation & Failure Engineering
**What Kimi did:**
- Built the volume multiplier simulation (duplicate orders with jitter)
- Designed the runtime measurement and status classification
- Created the cliff chart (runtime vs volume with dispatch window line)

**Example prompt we used:**
> "How would this algorithm break under 4x volume? Simulate it. Show runtime, wave count, and labor needs. Add a 3-minute dispatch window as a hard limit."

**What we added:**
- The three-limits framework (technical, business, implementation)
- The "emergency manual mode" narrative (AI recommends, humans decide)
- Regulatory context (pharma requires human sign-off, error rate floor)

---

### 5. Business Logic & Metrics
**What Kimi did:**
- Calculated before/after comparisons (labor saved, errors prevented, cost impact)
- Generated narrative bullet points for the presentation
- Suggested ROI calculations based on casebook data (RMB 9M annual losses)

**What we added:**
- Real casebook numbers (0.35% error rate, 2.5x temp staffing, 280% peak spike)
- Cost modeling (RMB 257 per error, RMB 6M annual savings projection)
- The honest caveat: "AI handles 80% brilliantly, humans handle the 20% edge cases"

---

## What Kimi Could NOT Do (The Human Layer)

| Task | Why Kimi Failed | What We Did Instead |
|------|----------------|---------------------|
| **Understand pharma regulations** | No domain knowledge of GSP, cold-chain compliance, or Chinese drug law | Researched casebook + industry standards, hardcoded regulatory constraints |
| **Design the demo narrative** | Generated generic tech demos, not storytelling | Wrote the 8-minute script with dramatic arc (crisis → rescue → limit) |
| **Know the professor's expectations** | No access to course rubric or past examples | Drew from past presentation experience (8-min pitch format) |
| **Judge visual appeal** | Suggested functional but bland UIs | Iterated on color, spacing, and animation for "wow factor" |
| **Stage the failure moment** | Suggested realistic but boring failure modes | Engineered the 400% cliff with emergency button for dramatic effect |

---

## Key Insight: AI as Collaborator, Not Black Box

This project demonstrates the casebook's guidance: **"Treat AI as a collaborator, not a black box."**

- **Kimi generated 80% of the code** (data loading, algorithm, UI, styling)
- **We engineered 20% of the value** (business logic, narrative arc, failure staging, regulatory context)
- **The limit is the story:** Without the human layer of pharma knowledge and presentation design, this would be a generic dashboard. The AI limit — where math meets reality — is what makes it memorable.

---

## Files Generated by Kimi

| File | Lines | AI-Generated % | Human-Added % |
|------|-------|---------------|---------------|
| `modules/data_loader.py` | ~120 | 85% | 15% (pharma fields) |
| `modules/wave_allocator.py` | ~140 | 80% | 20% (business rules) |
| `modules/limit_simulator.py` | ~130 | 90% | 10% (dispatch window) |
| `modules/metrics_engine.py` | ~90 | 75% | 25% (cost modeling) |
| `assets/style.css` | ~200 | 95% | 5% (color tweaks) |
| `app.py` | ~450 | 85% | 15% (narrative text) |
| `docs/ai_usage_log.md` | ~150 | 70% | 30% (honest reflection) |

**Total:** ~1,280 lines of code, ~85% AI-generated, ~15% human-engineered.

---

## Running the Demo

```bash
# 1. Navigate to project folder
cd flu-season-survival

# 2. Install dependencies
pip install streamlit pandas plotly

# 3. Place data in data/small/ (8 CSV files from professor)

# 4. Run the app
streamlit run app.py

# 5. Open browser at http://localhost:8501
```

---

*"AI doesn't replace the warehouse. It makes the warehouse possible during flu season."*
