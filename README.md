# Automotive Trends

**ENGR 315 final project · Python Warriors · Van Lawler and Luis Nieves**

Car SUVs led the five 2024 vehicle types in EPA real-world fuel economy, with an 18.64 MPG advantage over pickups. Horsepower alone explained little of the variation in fuel economy across 2024 Sedan/Wagon manufacturer groups. Across 2008–2024, Sedan/Wagon fleet acceleration improved overall, and 2023 had the fastest average 0–60 mph time at 7.4135 seconds.

[Phase 0 proposal (PDF)](Project_Proposal.pdf) · [Project report (Word)](Automotive_Trends_Report.docx) · [Presentation (Google Slides)](https://docs.google.com/presentation/d/1D18YLLtrj_JhsBiGS3f4kUvjuJfeZZfBP6UL8Rrsonk/edit?usp=sharing) · [Presentation (PowerPoint)](Automotive_Trends_Presentation.pptx)

## Motivation and dataset

We first worked together on an autonomous vehicle in ENGR 112 with Dr. Gipson. For our senior project, we returned to automotive engineering to investigate how fuel economy and performance differ across vehicle types, manufacturers, and model years.

The [EPA Automotive Trends Data Explorer](https://www.epa.gov/automotive-trends/explore-automotive-trends-data) provides the [CSV used here](table_export.csv). It contains 5,661 rows and 57 columns, with model years 1975–2024 and a separate preliminary 2025 label. The analyses use finalized years through 2024. The export contains aggregate records, including fleet totals and manufacturer averages. Selecting one aggregation level per question avoids counting overlapping totals. The original export date and portal filters are unavailable. The CSV fingerprint and tested software versions are in [the run environment](results/environment.txt).

The EPA estimates real-world MPG from standardized laboratory tests and uses gasoline-equivalent efficiency (MPGe) for battery-electric and plug-in hybrid vehicles in fleet fuel-economy figures. The EPA calculates most 0–60 times from vehicle attributes and uses outside sources for electric and hybrid vehicles. [EPA data methods](https://www.epa.gov/automotive-trends/about-automotive-trends-data) · [2025 EPA Automotive Trends Report, sections 2A and 3C](https://www.epa.gov/system/files/documents/2026-02/420r26001.pdf)

## Implementation and reproducibility

From the repository root, create an environment and run all three analyses.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python script.py
```

[script.py](script.py) runs the three analysis programs. [analysis_common.py](analysis_common.py) handles data loading, numeric conversion, least squares, and result exports. pandas filters the CSV and treats dashes and blanks as missing. NumPy fits the regression models, and Matplotlib saves figures without opening a plot window. The selected groups passed coverage and uniqueness checks, and no required numeric values were missing. Each question script can also run on its own with `python <filename>`. Each run prints the answer and writes a transcript, metrics CSV, and PNG to `results/`.

Both regressions minimize squared residuals. Q4 also tests production weighting by scaling each row and response by the square root of its production weight before fitting. R² measures the share of in-sample variation described by the line. RMSE measures the size of the residuals in the response units. The weighted metrics use production weights in the mean and squared-error calculations.

## Q2 · How much does fuel economy vary across vehicle types?

**Method.** Select the 2024 fleet aggregate for each of five mutually exclusive EPA types. Use each type’s published combined real-world MPG. Subtract the pickup value and divide the difference by pickup MPG to find the percentage gap.

| EPA vehicle type | Real-world MPG | MPG above pickups | Percent above pickups |
| --- | ---: | ---: | ---: |
| Car SUV | 39.19 | 18.64 | 90.71% |
| Sedan/Wagon | 33.49 | 12.94 | 62.96% |
| Minivan/Van | 26.10 | 5.55 | 27.00% |
| Truck SUV | 25.70 | 5.15 | 25.09% |
| Pickup | 20.55 | 0.00 | 0.00% |

**Decision.** Yes, there is a clear descriptive difference. The proposal’s expected 18.64 MPG gap matches Car SUVs versus pickups. An equal-type mean of Sedan/Wagon, Car SUV, and Truck SUV is 32.79 MPG, or 59.59% higher than pickups. That mean gives each type equal weight. Five class averages support a comparison of magnitude. Testing significance or explaining the gap would require finer-grained observations and information about powertrain, weight, and within-class variation.

![Five EPA vehicle types compared by 2024 real-world MPG](results/q2_vehicle_classes.png)

[Python source](q2_vehicle_classes.py) · [Terminal output](results/q2_output.txt) · [Metrics CSV](results/q2_metrics.csv)

## Q4 · How is horsepower related to fuel economy?

**Method.** Select 14 complete 2024 Sedan/Wagon manufacturer groups with positive production. Fit MPG = intercept + slope × HP by ordinary and production-weighted least squares on the same rows. Check Tesla’s influence by repeating the ordinary fit without its 100% battery-electric group.

| Fit | Groups | Intercept | Slope (MPG/HP) | R² | RMSE (MPG) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ordinary | 14 | 15.2225 | +0.09167 | 0.116 | 23.00 |
| Production-weighted | 14 | 11.1347 | +0.11983 | 0.190 | 16.11 |
| Ordinary, excluding Tesla | 13 | 34.5450 | −0.01096 | 0.051 | 4.11 |

**Decision.** No clear, stable horsepower–MPG relationship emerges. The ordinary fit reproduces the weak positive slope expected in the proposal. Even after production weighting, R² is only 0.190. Tesla’s large positive residual and the sign reversal in the sensitivity check show how much the slope can depend on the mix of manufacturers. The remaining sample still includes electrified vehicles. A stronger follow-up would separate powertrains, add vehicle weight, and use model-level data to test whether the relationship holds within groups.

![Manufacturer averages, fitted lines, and residuals for horsepower and MPG](results/q4_horsepower.png)

[Python source](q4_horsepower.py) · [Terminal output](results/q4_output.txt) · [Metrics CSV](results/q4_metrics.csv)

## Q5 · Which model year had the fastest average 0–60 mph time?

**Method.** Use one EPA Sedan/Wagon fleet average for each model year from 2008 through 2024. Identify the minimum directly from the 17 annual values. Separately, fit a least-squares line to the centered year and inspect the residuals.

**Result.** The fastest observed year was **2023 at 7.4135 seconds**. The trend line is **time (s) = 8.87739 − 0.07927 × (year − 2008)**, with R² = 0.927 and RMSE = 0.109 s. The average fell from 8.8335 s in 2008 to 7.8476 s in 2024. The 2024 average was 0.4341 s slower than 2023.

**Decision.** Yes, average acceleration times generally shortened during the study period. The line and the annual minimum reproduce the proposal’s expectations. The 2024 slowdown shows why the observed minimum and fitted trend answer different questions. Additional years and powertrain-specific data could help explain the 2023–2024 change.

![Annual Sedan/Wagon acceleration, observed minimum, fitted trend, and residuals](results/q5_acceleration.png)

[Python source](q5_acceleration.py) · [Terminal output](results/q5_output.txt) · [Metrics CSV](results/q5_metrics.csv)

## Overall conclusion

Each question required a different level of comparison. Vehicle-type averages support the 2024 MPG ranking. The manufacturer regressions show that horsepower alone describes little of the MPG variation in this mixed-powertrain sample. Annual fleet averages support an overall improvement in Sedan/Wagon acceleration within 2008–2024. These findings describe aggregates. Vehicle-level observations would help distinguish the roles of weight, powertrain, and other design characteristics.

## Individual reflections

### Van Lawler

I liked coming back to a subject that Luis and I first explored in ENGR 112. The most surprising part was how easy it was to get the right number and still describe it incorrectly. We reproduced the 18.64 MPG difference, but it belonged to Car SUVs versus pickups. The horsepower result made a similar impression on me. The slope changed direction when we excluded Tesla, which made me pay closer attention to the observations behind the equation and the differences between powertrains.

I feel more confident taking a CSV through filtering, plotting, and regression than I did at the start of the semester. I’ve also gotten better at checking the filtered rows and writing down my assumptions before interpreting a result. If I did this again, I’d record the export settings at the start, define every comparison before calculating it, and leave more time to explore separate powertrain groups. I’d also keep a short record of each decision as I went so the final report would be easier to write and verify.

The labs helped me understand how to turn least squares into Python code. I’d like one more lab on interpreting the result, using an influential point to show how the slope, residuals, and conclusion can change. That would have helped me connect the regression work in class to the decisions we had to make in this project.

### Luis Nieves

I enjoyed the opportunity to revisit a subject that Van and I initially explored in ENGR 112, especially given my personal and professional involvement in the automotive field. Having experience in automotive restoration as well as research on powertrain substitutions, I found it interesting to characterize and see the relationships to the braoder complex automotive systems rather than focusing on the narrow mechanical and design aspects. One of the most interesting findings was how the inclusion of electric vehicles influenced the relationship between horsepower and fuel economy, demonstrating how changes in automotive technology can affect traditional engineering assumptions.

Throughout this project, I became more comfortable working with large datasets, filtering relevant information, implementing regression models, and interpreting results using Python. I also gained a better appreciation for the importance of understanding the context behind the data before drawing conclusions.

If I were to conduct this project again, I would expand the analysis to distinguish between different powertrain types and incorporate additional variables such as vehicle weight. This could provide a better understanding of the relationship between vehicle performance and efficiency.

The labs throughout the semester provided a good foundation for implementing computational and statistical methods.
