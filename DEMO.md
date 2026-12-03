# Automotive Trends live demo

**Python Warriors · Van Lawler and Luis Nieves · 5:30 after the slide talk**

## Before presenting

Install the dependencies and run the analysis once on the presentation laptop. Keep the repository terminal, slide deck, and `results/` folder open. Increase the terminal font so the audience can read the output. The CSV and plotting libraries run locally.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python script.py
```

## Live run

| Demo time | Action | What to point out |
| --- | --- | --- |
| 0:00–0:35 | Show the dataset and three question files in the editor. | Explain the grain of an EPA row and why fleet totals and manufacturer rows are filtered separately. |
| 0:35–1:40 | Run `python q2_vehicle_classes.py`. Open `results/q2_vehicle_classes.png`. | Compare 39.19 MPG for Car SUVs with 20.55 for pickups. Dividing the 18.64 MPG gap by pickup MPG gives 90.71%. |
| 1:40–3:10 | Run `python q4_horsepower.py`. Open `results/q4_horsepower.png`. | Point to Tesla and compare +0.09167 MPG/HP with −0.01096 after excluding Tesla. Explain the low R² and why the second fit is a sensitivity check. |
| 3:10–4:35 | Run `python q5_acceleration.py`. Open `results/q5_acceleration.png`. | Find the 2023 minimum of 7.4135 s. Point to the 2024 slowdown and the downward fitted line. |
| 4:35–5:30 | Show the files regenerated in `results/` and take a question. | Each analysis regenerates a figure, metrics CSV, and text transcript. Keep the output visible while answering. |

On macOS, open a figure from the repository terminal with `open results/q2_vehicle_classes.png`, then use the corresponding Q4 and Q5 filenames. If a terminal or display issue interrupts the run, show the committed plots and transcripts in `results/` and say that they are saved outputs from the verified run.

## Questions to rehearse

- **Why use pickups as Q2’s baseline?** Pickups have the lowest observed MPG of the five groups, so the baseline is intuitive and consistent for each percentage.
- **What does excluding Tesla establish?** It shows that a single manufacturer group can influence the fitted slope. A powertrain-specific study would need a different dataset or breakdown.
- **Why is 2023 fastest if the line keeps falling into 2024?** The minimum comes from the reported annual averages. The line summarizes the full 17-year trend.
