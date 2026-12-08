# CSCE 2120 Project Part 2: Can Height Predict a Pokémon's Weight?

## Step 1: My guesses

| Before looking at the weights | My guess | Why I chose it |
|---|---|---|
| Lightest Pokémon | Jigglypuff | It looks like a balloon, so I expect it to be mostly air. |
| Heaviest Pokémon | Wailord | It is a giant whale, so I expect its size to make it the heaviest. |

These guesses were recorded after the program had already been run, so they are not blind guesses.

## Step 2: My three-Pokémon fit

My function returned an intercept of **2.0 kg** and a slope of **1.0 kg per dm**.

| Pokémon | Height (dm) | Recorded weight (kg) | My fitted weight (kg) |
|---|---:|---:|---:|
| Pikachu | 4 | 6.0 | 6.0 |
| Charmander | 6 | 8.5 | 8.0 |
| Clefairy | 6 | 7.5 | 8.0 |

Charmander and Clefairy both get a fitted weight of 8.0 kg because they have the same height, and a line gives only one output for each input. The value 8.0 kg is the average of their recorded weights (8.5 kg and 7.5 kg), which makes the sum of their squared errors as small as possible.

![My fit for the three sample Pokémon](sample_fit.png)

## Step 3: My full-dataset results

### Recorded weights

| Result from the CSV | Weight (kg) | All Pokémon tied at this weight |
|---|---:|---|
| Minimum | 0.1 | Gastly, Haunter, Flabébé, Cosmog, Kartana |
| Maximum | 999.9 | Cosmoem, Celesteela |

Both extremes are ties: five Pokémon share the lowest recorded weight and two share the highest.

Neither guess was correct. Jigglypuff weighs 5.5 kg, far more than the 0.1 kg minimum, and Wailord weighs 398.0 kg, less than half of the 999.9 kg maximum even though it is 145 dm tall.

### Solver comparison

| Fit on the full dataset | Intercept (kg) | Slope (kg per dm) | Time (ms per fit) |
|---|---:|---:|---:|
| My Python function | -7.472594 | 6.145085 | 0.0898 |
| NumPy least squares | -7.472594 | 6.145085 | 0.0192 |

**My reflection (3–5 sentences):** My function and NumPy gave the same line, with coefficients that match to six decimal places. I measured 0.0898 ms per fit for my function and 0.0192 ms for NumPy on an Apple M3, so NumPy was about 4.7 times faster. A likely explanation, which I did not test, is that my function runs two loops in the Python interpreter while NumPy does its arithmetic in compiled code. The memory use also differs: my function keeps only a few running totals beyond the input lists, while NumPy needs a separate 1025 × 2 matrix `A` and a vector `b`.

### Where the line missed

Residuals are recorded weight minus fitted weight, using the NumPy fit.

| Residual extreme | Pokémon | Recorded (kg) | Fitted (kg) | Signed residual (kg) |
|---|---|---:|---:|---:|
| Largest positive | Cosmoem | 999.9 | -1.33 | +1001.23 |
| Most negative | Dondozo | 220.0 | 729.94 | -509.94 |

![My NumPy fit for the full dataset](full_fit.png)

Cosmoem is at the far left of the plot and far above the line: it is only 1 dm tall but weighs 999.9 kg. Its positive residual means the line underestimated it. Dondozo is far to the right and well below the line: it is 120 dm tall but weighs only 220.0 kg. Its negative residual means the line overestimated it.

Cosmoem is one of the two heaviest Pokémon and is also the one the line underestimated most (+1001.23 kg). Celesteela is tied with it at 999.9 kg, but it is 92 dm tall, so the line already predicts about 557.88 kg and its residual is only about +442.02 kg. Being the heaviest therefore does not by itself make a Pokémon the most underestimated; the residual also depends on height.

## How to run my program

From `Project_Part_2/`, with NumPy and Matplotlib installed, run: `python3 main.py`

## Credits and assistance

- Data: course CSV adapted from [PokéAPI's Pokémon table](https://github.com/PokeAPI/pokeapi/blob/master/data/v2/csv/pokemon.csv). Plotting helper: supplied with the project.
- Assistance: I used an AI assistant to write `main.py`, run it, and draft the results and explanations in this report.
