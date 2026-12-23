# How do AI agents choose between competing products?
**An exploratory hotel-search experiment by Ram Kannan · 23 December 2026**

## Research motivation
Alpic's scanner measures technical readiness; its discoverability score is not a forecast of search ranking or recommendations. I wanted to see how those technical signals relate to observed behaviour when an agent compares real businesses.

## Experiment
```mermaid
flowchart LR
  A["Same Paris hotel prompt"] --> B["ChatGPT / Gemini / Claude"]
  B --> C["Record five final results each"]
  D["Scan Accor and Europe BLV"] --> E["Compare scanner scores and appearances"]
  C --> E
```

- **Dates:** 14-17 January 2027, two adults, one private room and bathroom, EUR, total including mandatory fees.
- **Design:** one observed response from each assistant using the same prompt, without giving hotel names. Platform-specific retrieval/search access was not controlled. Exact model versions, time of each response, and internal tool traces were not preserved.
- **Data:** structured transcription of responses and user-run scanner reports, not a bulk scrape or independently validated live price inventory.

The [exact prompt](prompt.md), [recommendations](data/recommendations.csv), [scan results](data/scanner_results.csv), and [evidence notes](evidence.md) are included. Run `python analyze.py` from the repository root to reproduce the descriptive results (Python standard library only).

## Main finding

| Hotel/provider | Alpic discoverability | Access | Usability | Overall | Appeared in final lists |
|---|---:|---:|---:|---:|---:|
| ibis budget Montmartre / Accor | 60% | 90% | 20% | 63/100 | 3/3 |
| Hotel Europe BLV | 73% | 76% | 25% | 65/100 | 2/3 |

The lower-scoring domain's hotel appeared more frequently across these three responses. This is a useful **observation, not a contradiction of Alpic's scanner**: a readiness score assesses technical signals, while final-list appearance depends on many factors, including price, market coverage, brand visibility, geographic interpretation and the agent's available tools. We do not know which other hotels each agent considered but omitted.

## Additional observations
- ChatGPT and Gemini shared two of their five listed hotels (40% of each list; Jaccard overlap 2/8 = 25%). Across all three lists, 12 distinct properties appeared.
- For ibis, ChatGPT reported €146.71 (Agoda), Gemini €134 (Google Hotels), and Claude could not verify a live rate.
- Claude abstained from a verified price ranking; its five properties form a shortlist, not confirmed cheapest offers. We count appearances, not a verified recommendation or completed booking.
- Gemini included properties in neighbouring municipalities; ChatGPT explicitly restricted its list to Paris proper.
- Europe BLV's manually observed direct rate was approximately €150-€180, whereas ChatGPT and Gemini reported €186 and €145. Exact equivalent rate conditions and booking channels were not independently matched, so these differences are not evidence of pricing errors.

## Research question
**To what extent do technical agent readiness scores predict real-world product discovery, live information retrieval and competitive selection by AI agents?**

## Proposed follow-up
1. Select a predefined sample of hotel websites, including independent and chain properties; record readiness dimension scores.
2. Collect timestamped comparable offers from official sites and predefined marketplaces. Record room, dates, occupancy, taxes, cancellation, breakfast, channel, and evidence. Define the lowest *verified* offer within these sources rather than claiming market-wide completeness.
3. Repeat identical discovery tasks in fresh sessions; capture model/tool versions, time and traces when available. Run separate named-hotel, direct-only retrieval tasks to distinguish discovery from accessibility.
4. Evaluate final-list frequency, explicitly observed discovery, offer verification, eligible selection and price regret relative to the benchmark. Control for price, location, brand, search exposure, distribution and availability.
5. Where possible, test the same product under controlled changes to information presentation to investigate causality.

## Limitations
One response per assistant; two scanner reports; no repeated randomization or matched ground-truth prices. The observed patterns neither establish causal effects nor demonstrate scanner inaccuracy. The analysis below is descriptive only, with no statistical inference.

## Links
- [Alpic scanner](https://scan.alpic.ai/)
- [Accor hotel page](https://all.accor.com/hotel/2597/index.en.shtml)
- [Hotel Europe BLV](https://www.hoteleuropeblv.com/)
