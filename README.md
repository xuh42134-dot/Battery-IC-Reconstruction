# Battery IC reconstruction

Research materials for **Auditing Time-Series Reconstruction and Feature Fidelity for Battery State-of-Health Estimation**  
Hao Xu, Le Sun, Zhiguo Qu, Yanchun Zhang, and Ghulam Muhammad

How much does a lower curve error tell us about the accuracy of a reconstructed incremental capacity (IC) peak? The benchmark compares reconstruction methods on 168 chronological queries from 14 NASA and CALCE cells. Each method sees the same measured window and eligible history for a given query.

## Files

- [Supplementary methods and results](Supplementary_Materials.pdf) covers the recorded short discharges, registration diagnostics, transfer results and reconstruction examples.
- [Supplementary File S1](Supplementary_File_S1.zip) contains the scripts, processed data, experiment settings, saved predictions and figures.
- [verify_results.py](verify_results.py) checks the archive and recalculates five reported values from the saved cell means.

## Check the reported values

Save the script and the S1 archive in the same directory. Run the following command with Python 3.10 or later. The script uses the standard library and reads the CSV files directly from the archive.

~~~sh
python verify_results.py
~~~

With 50% of the curve withheld at 30 dB, the eight-cell mean difference between the convex mixture and the top-ranked donor was −0.000197 (Ah/V)² for suffix MSE and +5.26 mAh/V for peak-height MAE. Each cell receives equal weight.

The exploratory capacity-retention comparison used six additional NASA cells at 75% missingness and 30 dB.

| Peak supplied to the ridge model | MAE (percentage points) |
| --- | ---: |
| Convex fit | 1.27 |
| Locally compensated fit | 1.19 |
| Most recent complete record | 1.03 |

These checks use archived results. To rerun the experiments, follow the instructions below.

## Reproduce the experiments

Extract the S1 archive into a working directory. Keep the original archive because some scripts write new results alongside their inputs.

| Analysis | Start here after extraction |
| --- | --- |
| Main benchmark and endpoint replay | `Reproduction/README.md` |
| Additional NASA cells and capacity retention | `Reproduction/Extension/README.md` |
| Single-channel SAITS comparison | `Reproduction/SAITS/README.md` |
| Matched alignment variants | `Reproduction/Matched_Alignment_Ablation/README.md` |
| Recorded short discharges | `Reproduction/Recorded_Cutoffs/README.md` and `Reproduction/Recorded_Cutoff_Followup/README.md` |
| Figures 1–8 and S1 | `Figures/` |

The main benchmark was developed with NumPy 2.3.5 and pandas 3.0.1. Use Python 3.12 for those versions. The SAITS comparison also requires PyTorch. Some plotting scripts use fonts from the Windows Fonts directory.

For CS2-24 and CS2-25, a complete discharge recorded before the short trace supplies the reference capacity. The paired label is withheld until scoring. This experiment estimates capacity retrospectively.

## Data sources and attribution

The original measurements are available from the [NASA Ames Prognostics Data Repository](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/) and the [University of Maryland CALCE battery database](https://calce.umd.edu/battery-data). Consult each provider's terms for reuse and attribution. The archive includes processed inputs. Repeating the extraction from source measurements requires the corresponding original files.

The [SAITS implementation](https://github.com/WenjieDu/SAITS) retains its upstream MIT license and attribution. The archived SAITS README identifies the exact upstream revision.
