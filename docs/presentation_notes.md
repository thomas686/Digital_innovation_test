# Presentation Notes — 8-Minute Demo Script

**Event:** Final Demo Day | SDC MSc Innovation Management 2026
**Date:** June 10, 2026
**Project:** Flu Season Survival — Smart Warehouse Sorting AI
**Team:** [Your team name]
**Time:** 8 minutes exactly

---

## Setup Checklist (Before You Start)

- [ ] Laptop charged, plugged in
- [ ] Streamlit app running (`streamlit run app.py`)
- [ ] Browser open at `localhost:8501`, zoomed to 125%
- [ ] Backup video screen-recorded (5 min walkthrough)
- [ ] `docs/ai_usage_log.md` printed or on second screen
- [ ] Water bottle within reach
- [ ] Timer visible (phone or watch)

---

## The Script (Word-for-Word Guide)

### 0:00 — 0:30 | THE HOOK

**[Screen: Title slide or app header]**

> "January 15th, 2026. Flu season peak. Our pharmaceutical warehouse in Jiangsu just received 250,000 orders — nearly triple the normal volume. The next-day delivery promise is breaking. Pickers are overwhelmed. Cold-chain drugs are scattered across the floor. And the 3-hour dispatch window? It's closing in 90 minutes."

**[Pause. Let the crisis sink in.]**

> "This is not a hypothetical. This is the reality for China's largest pharma distributor: 128 logistics centers, 423,600 SKUs, and a 0.35% error rate that costs 9 million RMB every year in returns."

**[Click to Tab 1: Crisis]**

---

### 0:30 — 1:30 | THE CRISIS (Tab 1)

**[Screen: Crisis metrics — red numbers]**

> "This is what manual sorting looks like. 5,400 orders in our small dataset, but scale that up and you're looking at 90,000 lines per day. Each order averages 3 to 5 SKUs. That means pickers are walking back and forth across the warehouse, opening cold storage doors, grabbing ambient items, going back for frozen — all for one order."

**[Point to the temperature zone chart]**

> "Look at this fragmentation. Cold-chain items are mixed with ambient in the same waves. Every door opening risks temperature breach. Every extra step wastes time. And during flu season, we don't have time."

**[Point to the hourly arrival chart]**

> "Sixty percent of orders arrive between 10 AM and 2 PM. The crush is real. Manual sorting cannot reshuffle fast enough. By the time pickers finish wave 1, wave 5 is already late."

**[Point to the warehouse breakdown]**

> "And it's not just one warehouse. Three facilities in our dataset, but the real company has 128. The problem scales exponentially."

---

### 1:30 — 3:30 | THE AI RESCUE (Tab 2)

**[Screen: Tab 2 — AI Rescue]**

> "So we built an AI wave allocator. Here's what it does."

**[Click 'GENERATE WAVES' button. Wait for the spinner. This is your dramatic moment.]**

> "In under 2 seconds, the AI has analyzed every SKU's temperature zone, expiry date, ABC class, and order priority. It has grouped 5,400 order lines into optimized waves. Watch the numbers change."

**[Screen: Metrics flip from red to green]**

> "Labor hours drop 40 percent. Why? Because pickers now walk in straight lines, not zigzags. Single-temperature waves mean fewer door openings. And look at this: 85 percent of waves are temperature-pure. Cold-chain integrity is protected."

**[Point to the error rate]**

> "Errors drop from 0.35 percent to 0.14 percent. That's not magic — it's verification. The AI flags high-risk items, and pickers double-check. In pharma, one wrong shipment can be a recall."

**[Point to the top waves table]**

> "Wave 1 gets the urgent cold-chain items. Wave 2 gets the near-expiry stock. Wave 3 gets the high-velocity A-class SKUs. Every wave has a purpose. Every picker knows exactly what to grab and in what order."

**[Pause. Let the audience absorb the improvement.]**

> "But here's the thing. AI is not a magic wand. It has limits. And we need to know exactly where those limits are."

---

### 3:30 — 5:00 | THE LIMIT (Tab 3)

**[Screen: Tab 3 — The Limit]**

> "So we stress-tested it."

**[Drag slider to 100% — show baseline]**

> "At normal volume, the AI allocates waves in 12 seconds. Well under the 3-minute dispatch window."

**[Drag slider to 280% — flu season peak]**

> "At 280 percent — flu season peak — it still works. Runtime is 45 seconds. Labor is down. Errors are down. The next-day promise holds. This is the sweet spot."

**[Drag slider to 400% — the cliff]**

> "But now watch what happens at 400 percent."

**[Click 'RUN STRESS TEST'. Wait for the red alert.]**

> "Runtime: 4 minutes and 12 seconds. The dispatch window is 3 minutes. The AI has produced a mathematically perfect wave allocation. But it arrived 1 minute too late."

**[Point to the red alert banner]**

> "This is the first limit: **technical**. The algorithm scales linearly, but the warehouse doesn't. At 400% volume, the sort-and-group operations exceed real-time constraints. The math is correct. The hardware is too slow."

**[Point to the cliff chart]**

> "Look at this curve. Green is optimal. Yellow is stressed. Red is broken. The red line crosses the 3-minute window at exactly 350%. That's our cliff."

---

### 5:00 — 6:30 | THE THREE LIMITS

**[Screen: The three-limits explanation panel]**

> "We found three limits, and each one teaches us something different."

> "**Technical limit:** The algorithm is O(n log n). It breaks at scale. We could throw more servers at it, but in a warehouse, you don't have a data center. You have a laptop and a printer."

> "**Business limit:** The 3-minute dispatch window is non-negotiable. AI doesn't know that. It happily computes for 4 minutes and produces a perfect plan that arrives 1 minute too late. The AI optimizes within data. It doesn't negotiate with deadlines."

> "**Implementation limit:** Even when AI works, pharma regulations require human sign-off on every wave. The 0.35% error rate has a floor. Double-checking is mandatory. AI can't replace liability."

**[Click the emergency button — if you want extra drama]**

> "So what do we do? We activate manual override. The AI still recommends. But humans decide. This is not a failure of AI. This is the design. AI handles the 80% routine. Humans handle the 20% exceptions."

---

### 6:30 — 7:30 | BUSINESS IMPACT & AI TRANSPARENCY

**[Screen: AI Usage panel in sidebar, or scroll to footer]**

> "Let me show you how we built this."

**[Open the 'How We Built This with Kimi' expander in the sidebar]**

> "Eighty-five percent of this code was generated by Kimi AI. The data loader, the algorithm, the dashboard, the styling — all AI. But the 15% that matters? That's us. The pharma business rules. The narrative arc. The failure mode engineering. The honest admission that AI has limits."

> "This is what the casebook means by 'treat AI as a collaborator, not a black box.' Kimi gave us the tools. We gave it context."

**[Close sidebar, return to main view]**

> "The business impact? At 280% volume, we save 40% on labor and prevent 60% of errors. That's roughly 6 million RMB in avoided return losses annually. But the real value is this: during flu season, the warehouse doesn't collapse. The next-day promise holds. And patients get their medication on time."

---

### 7:30 — 8:00 | THE CLOSE

**[Screen: Any tab, or the footer quote]**

> "So here's our takeaway. AI doesn't replace the warehouse. It makes the warehouse possible during flu season."

> "The algorithm is brilliant at 280%. It breaks at 400%. And that's exactly what we needed to know. Because in pharma, knowing where AI fails is just as important as knowing where it succeeds."

**[Pause. Smile.]**

> "Thank you. We're happy to take questions."

---

## Anticipated Questions & Answers

**Q: "Is this a real system or a simulation?"**
> "It's a real algorithm running on real data provided by our professor. The wave allocation logic is genuine — it groups by temperature, expiry, and priority. The 'what-if' simulation duplicates orders with randomization, but the runtime measurements are real."

**Q: "Why did you choose to show AI failing?"**
> "Because honest AI is better than hype. The casebook asks us to showcase limits. In pharma, a system that claims to be perfect is dangerous. We need to know the cliff."

**Q: "Could you fix the 400% break with better hardware?"**
> "Technically, yes. But in a warehouse, you don't have cloud compute. You have edge devices. And even with faster hardware, the 3-minute window is a business constraint, not a technical one."

**Q: "How much of this did Kimi actually build?"**
> "About 85% of the code. But 100% of the business logic, narrative, and limit analysis came from our team. AI wrote the sentences. We wrote the story."

**Q: "What about the BIG dataset?"**
> "We've validated the algorithm on 10x data — 3,000 SKUs, 30 warehouses, 54,000 orders. The logic holds. The cliff shifts slightly higher because of economies of scale, but the limit remains."

---

## Emergency Backup Plan

**If Streamlit crashes during demo:**
1. Smile. Say: "Let me show you the recorded version while we restart."
2. Play the 5-minute backup video.
3. Continue Q&A as if nothing happened.

**If the 'GENERATE WAVES' button is slow:**
1. The spinner is your friend. It builds suspense.
2. If it takes >5 seconds, say: "Even AI needs a moment to think during flu season."

**If a judge asks a technical question you can't answer:**
1. Be honest: "That's a great question. We used Kimi to generate the core algorithm, and we focused our time on the business logic and presentation. Let me check the code and get back to you."
2. Redirect to the AI usage log: "Our documentation in `docs/ai_usage_log.md` has the full technical breakdown."

---

## Timing Checkpoints

| Time | Checkpoint | Action if Behind |
|------|-----------|----------------|
| 0:30 | Hook complete, Crisis tab open | Skip one chart, keep moving |
| 1:30 | Crisis complete, moving to Rescue | Cut one metric card |
| 3:30 | Rescue complete, moving to Limit | Skip the wave breakdown table |
| 5:00 | Limit cliff shown, red alert visible | Cut the emergency button demo |
| 6:30 | Three limits explained | Skip the AI usage panel, mention it verbally |
| 7:30 | Business impact stated | Go straight to close |
| 8:00 | Close complete | Stop talking. Smile. |

---

## Final Notes

- **Speak slowly.** 8 minutes is longer than you think.
- **Point at the screen.** Judges look where you point.
- **Pause after key numbers.** Let them sink in.
- **Make eye contact.** Not with the screen — with the judges.
- **Have fun.** If you're enjoying it, they're enjoying it.

**Good luck. You've got this.** 🚀
