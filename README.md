# First-pass success in photomask inspection

A photomask can pass inspection after a retry. If a report keeps only the final result, engineers lose the first failure and a chance to find a recurring problem.

**[Watch the 42-second video](https://haitdong.github.io/photomask-inspection-fpsr/watch.html)**  ·  **[Try the interactive demo](https://haitdong.github.io/photomask-inspection-fpsr/)**  ·  [Read the Python example](example/fpsr.py)

[![Animation of an optical tool scanning a patterned photomask. Watch the full 42-second walkthrough.](showcase.gif)](https://haitdong.github.io/photomask-inspection-fpsr/watch.html)

## What I built

I built a workflow that pulls equipment and inspection logs from optical tools, joins them to manufacturing records, and reconstructs each inspection. Engineers can see which products and detectors recur in first-pass failures, then investigate the failure reasons and sensitivity settings.

| Step | Engineering decision |
| --- | --- |
| Collect | Use PowerShell to organize logs and settings by tool and month. Retrieve production and defect records with SQL. |
| Reconstruct | Use Python to match events by tool and timestamp, preserve the first outcome and associate retries with the original inspection. |
| Verify | Count a valid zero separately from an unknown value. Hold the official report if a required tool's logs are missing. |
| Report | Compare first-pass success by mask type. Review failure patterns by detector and product before deciding what to investigate. |

## Try one change

Open **04 Calculate** in the [demo](https://haitdong.github.io/photomask-inspection-fpsr/). Change one amber Type B result to a pass, then select **05 Report**. Type B rises from 2/4 to 3/4, and overall first-pass success rises from 80% to 90%. Use **Reset example** to return to the original case.

The denominator is the number of eligible inspections. A retry does not add another inspection. The initial example has 6/6 Type A passes and 2/4 Type B passes, so the overall rate is **8/10 = 80%**. Averaging the two percentages would give 75% and ignore the different group sizes.

## Run the example

```sh
python example/fpsr.py
```

The [standalone example](example/fpsr.py) uses Python 3.10+ and the standard library. It includes a successful retry and a duplicate record. The [interactive presentation](docs/index.html) also runs offline when downloaded and opened in a browser.

All demo records and percentages are illustrative. This repository contains a public reconstruction of the workflow, without production code, equipment logs or product identifiers.

[Hai Dong](https://github.com/haitdong) · [Engineering portfolio](https://haitdong.github.io/) · [Video file (MP4)](docs/FPSR_Walkthrough.mp4)
