# 50 Years of Terror

A data-driven narrative through five decades of global terrorism, from the first hijackings of 1970 to the fragmented violence of 2021.

## Overview

This project uses the **Global Terrorism Database (GTD)** — 214,000+ incidents across 180+ countries — to tell the story of how political violence evolved over half a century. The narrative is structured in four acts, each defined by shifts visible in the data itself.

| Act | Period | Title |
|-----|--------|-------|
| I | 1970–1989 | The Birth of Modern Terrorism |
| II | 1990–2000 | The Quiet Before the Storm |
| III | 2001–2014 | The Age of Mass Casualty |
| IV | 2015–2020 | The New Landscape |

## Live Project

Open `Final Project.html` in a browser to view the full scrollytelling experience.

## Project Structure

```
├── Final Projects.html         # Main scrollytelling page
├── theme.py                    # Plotly theme config (colors, layout)
├── charts/
│   ├── act1_*.html             # Act I interactive charts
│   ├── act2_*.html             # Act II interactive charts
│   ├── act3_*.html             # Act III interactive charts
│   ├── act4_*.html             # Act IV interactive charts
│   ├── act4_closing_infographic.html
│   └── dashboard.html          # Linked-view interactive dashboard
├── images/                     # Editorial photographs per act
├── notebooks/
│   ├── act1.ipynb
│   ├── act2.ipynb
│   ├── act3.ipynb
│   ├── act4.ipynb
│   └── dashboard.ipynb
├── llm_usage.pdf               # LLM usage log
└── progress_log.pdf            # Progress log
```

## Data Source

**Global Terrorism Database (GTD)**
National Consortium for the Study of Terrorism and Responses to Terrorism (START), University of Maryland.
Coverage: 1970–2021 | 214,666 incidents | 135 variables

## Visualizations

The project features interactive Plotly charts including:

- Frequency line charts with annotated phases
- Treemaps of attack types and weapon usage
- Choropleth maps showing geographic shifts
- Sankey diagrams of regional violence flow
- Heatmaps of organization lifecycles
- Slope charts of casualty redistribution
- A linked-view dashboard (timeline + region breakdown)

## Tech Stack

- **Narrative**: HTML, CSS (custom dark theme with CSS variables)
- **Charts**: Python, Plotly, Pandas, NumPy
- **Dashboard**: Plotly JS (standalone linked-view)
- **Data Processing**: Jupyter Notebooks

## Team

Ishika, Mingyang, Sebastian

## Acknowledgments

Data provided by START, University of Maryland. This project was created for academic purposes.