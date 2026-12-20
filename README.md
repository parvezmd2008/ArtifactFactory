# ArtifactFactory

ArtifactFactory collects structured findings and recommendations and turns them into a Word report, an Excel dashboard, a PowerPoint presentation, and a chart.

## Quick start

```sh
python -m pip install -r requirements.txt
python main.py
```

Enter a company, reviewer, department, and the requested findings and recommendations. The chart recognizes the statuses `Approved`, `Review`, and `Rejected`. The run writes a new `data.json` and saves the generated files under [`output/`](output/). Use sample data when exploring the project.

## Repository layout

| Path | Purpose |
| --- | --- |
| [`main.py`](main.py) | Runs the complete workflow and reports failures |
| [`builders/`](builders/) | Interactive input, chart creation, and document generators |
| [`data.json`](data.json) | Example of the JSON the generators consume |
| [`output/`](output/) | Examples of the generated Word, Excel, PowerPoint, and chart files |
| [`requirements.txt`](requirements.txt) | Python dependencies |

To generate files from input already in `data.json`, run these commands from the repository folder.

```sh
python builders/chart_generator.py
python builders/docx_builder.py
python builders/xlsx_builder.py
python builders/pptx_builder.py
```

The document and slide builders use the generated chart, so run the chart builder first.
