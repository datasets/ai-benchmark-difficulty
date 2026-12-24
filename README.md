At the end of 2024 the best AI model could be expected to get half marks or better on 20 of these 59 tests. A year later it was 40. By December 2026 it was all 59. Each test's difficulty is on the same scale as the models' scores, so the two can be compared directly. Figures quoted here are from the download of 24 December 2026.

## What stands out

- **The two hardest tests have only just been reached.** CL-bench and the Remote Labor Index, which sets paid freelance jobs, both sit at 177. So does the best model, OpenAI's GPT-Ada.
- **New tests are much harder.** The typical test released in 2026 is at 163. The hardest one here from before 2025 is at 154.
- **Many tests are nearly used up.** GPT-Ada is expected to score over 95% on 29 of the 59, which leaves little room to tell it from a better model.

## Data

`data/benchmarks.csv` has one row per test: name, release date, difficulty, slope, and the first model whose score reached the difficulty.

Difficulty means this: a model whose score equals it is expected to get half marks. Slope says how quickly expected marks rise as models improve. The formula is expected mark = 1 / (1 + e^(-slope × (score - difficulty))).

## Caveats

- **These are expectations, not results.** "First model at this level" is the earliest-released model with a high enough overall score. It may never have sat that test. DataHub works it out from Epoch's scores.
- The best model clears the hardest test by less than a tenth of a point, far inside the margin of error, so "all 59" could easily become 57 or 58 after an update.
- Tests are chosen by Epoch. Most from before 2023 are here because they were widely used, not because they were typical.
- Difficulties shift a little each time Epoch refits the index.
- Some names mark versions of one test, such as the four FrontierMath rows.

## Source and licence

Epoch AI, [Epoch Capabilities Index](https://epoch.ai/eci), benchmark difficulty and slopes. Epoch AI says: "Epoch AI's data is free to use, distribute, and reproduce provided the source and authors are credited under the Creative Commons Attribution license." That is CC BY 4.0. Please credit Epoch AI. We renamed the columns, rounded the figures and added the two "first model" columns.

The models' own scores are in [Epoch Capabilities Index: AI Model Scores](https://datahub.io/core/ai-capabilities-index).

## Upkeep

Updated weekly from Epoch AI's files.
