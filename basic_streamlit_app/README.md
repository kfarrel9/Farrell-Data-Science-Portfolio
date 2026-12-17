# Palmers Penguins Explorer

## TLDR (Too Long; Didn't Read)

Three penguin species, one interactive app! Explore the differences between Adelie, Chinstrap, and Gentoo penguins through interactive filters, summary statistics, visualizations, maps, and fun facts.

<table>
  <tr>
    <td><b>Adelie Penguin</b></td>
    <td><b>Chinstrap Penguin</b></td>
    <td><b>Gentoo Penguin</b></td>
  </tr>
  <tr>
    <td><img src="Adelie Penguin.png" width="300" alt="Adelie Penguin"></td>
    <td><img src="Chinstrap Penguin.png" width="300" alt="Chinstrap Penguin"></td>
    <td><img src="Gentoo Penguin.png" width="300" alt="Gentoo Penguin"></td>
  </tr>
</table>

## Project Overview

This app allows users to better understand the differences between various penguin species: Adelie, Chinstrap, and Gentoo

Users can interact with different features in each species tab, including filters, summary statistics, graphs, maps, and fun facts.

## Project Access
- [View the Python Code](https://github.com/kfarrel9/Farrell-Data-Science-Portfolio/blob/main/basic_streamlit_app/main.py)

## Project Features
- Explore Adelie, Chinstrap, and Gentoo penguins in separate tabs
- Filter penguins using interactive Streamlit widgets
- View summary statistics for each species
- Explore different visualizations, including scatterplots, boxplots, and maps
- Learn fun facts about each penguin species

## Data and Data Preparation
The app uses the Palmer Penguins dataset, which includes information such as species, island, sex, body mass, bill measurements, and flipper length.

## Methodology

### Exploratory Data Analysis

Exploratory data analysis is used to examine relationships between different penguin characteristics and identify similarities and differences between species.

### Interactive Filtering

Streamlit widgets allow users to filter the dataset based on their selections. The displayed information and visualizations update in response to these selections.

### Summary Statistics

Summary statistics allow users to better understand the physical characteristics of each penguin species.


## Results and Visualization

### Scatterplots

Scatterplots allow users to explore relationships between different numerical characteristics of penguins.

### Boxplots

Boxplots are used to visualize the distribution and variability of penguin measurements.

### Geographic Maps

Maps allow users to explore the geographic locations associated with the penguins in the dataset.

### Key Findings and Limitations

This project demonstrates how interactive visualizations can make exploratory data analysis more accessible. Users can explore differences in physical characteristics and geographic locations across the three penguin species.

However, the dataset is limited to three penguin species observed in a specific geographic region and does not represent all penguin species.


## How to Run Locally

1. Clone this GitHub repository.
2. Open the project in VS Code.
3. Make sure Streamlit is installed.
4. Run the following command in the terminal:

```bash
streamlit run basic_streamlit_app/main.py
```

## Libraries and Skills

| Library | Purpose |
|---|---|
| Streamlit | Interactive application development |
| Pandas | Data manipulation and filtering |

## References
- [Streamlit Documentation](https://docs.streamlit.io/)








