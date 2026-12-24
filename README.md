The typical AI test released in 2026 is harder than any test here from before 2025. This table gives the difficulty of 59 AI tests on the same scale as the models' scores, so the two can be compared directly. Figures quoted here are from the download of 24 December 2026.

## What stands out

- **Tests are getting harder fast.** The typical test released in 2026 is at 163. The hardest from before 2025 is at 154.
- **The best model's score has now caught up with the hardest tests.** CL-bench and the Remote Labor Index, which sets paid freelance jobs, both sit at 177, and so does OpenAI's GPT-Ada. By the index, it should get about half marks on them.
- **Nobody has actually done that yet.** The best mark so far is 28% on CL-bench and 41% on the Remote Labor Index, both by other models. On 11 of the 59 tests no model in Epoch's file has reached 50%.
- **Many tests are nearly used up.** GPT-Ada's score implies over 95% on 29 of the 59, which leaves little room to tell it from a better model.

## Data

`data/benchmarks.csv` has one row per test: name, release date, difficulty, slope, the first model whose score reached the difficulty, and the best actual mark with the model that got it.

Difficulty means this: a model whose score equals it is expected to get half marks. Slope says how quickly expected marks rise as models improve. The formula is expected mark = 1 / (1 + e^(-slope × (score - difficulty))).

## Caveats

- **"First model at level" is an expectation, not a result.** It is the earliest-released model with a high enough overall score. It may never have sat that test. For real results use the best mark columns.
- Not every model has sat every test. Some best marks belong to older models because the newest ones haven't been tried.
- Marks are after Epoch puts every test on a 0 to 100% scale, so a few differ from the raw score its makers publish.
- The hardest tests are very close to the best model's score. Six sit above the low end of Epoch's range for GPT-Ada.
- Epoch chooses the tests. It added older, easier ones partly to stretch the scale.
- Difficulties shift a little each time Epoch refits the index.
- Some names mark versions of one test, such as the four FrontierMath rows.

## Source and licence

Epoch AI, [Epoch Capabilities Index](https://epoch.ai/eci), benchmark difficulty and slopes. Epoch AI says: "Epoch AI's data is free to use, distribute, and reproduce provided the source and authors are credited under the Creative Commons Attribution license." That is CC BY 4.0. Please credit Epoch AI. We renamed the columns, rounded the figures and worked out the "first model" and "best mark" columns from Epoch's model scores and results files.

The models' own scores are in [Epoch Capabilities Index: AI Model Scores](https://datahub.io/core/ai-capabilities-index).

## Upkeep

Updated weekly from Epoch AI's files.
