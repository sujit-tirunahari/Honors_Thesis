
import pandas as pd

from plotnine import (
    ggplot,
    aes,
    geom_jitter,
    facet_wrap,
    labs,
    theme_bw,
    theme,
    element_text,
    coord_cartesian,
    scale_color_manual
)


coverage_file = snakemake.input[0]
output_plot = snakemake.output[0]

#for a subset of flies
SEX_MAP = {
    "Y1695422": "female",
    "Y1695423": "female",
    "Y1695424": "female",
    "Y1695428": "female",
    "Y1695429": "female",
    "Y1695430": "male",
    "Y1695431": "female",
    "Y1695432": "female",
    "Y1695609": "female",
    "Y1695610": "male",
    "Y1695611": "male",
    "Y1695617": "male",
}


df = pd.read_table(coverage_file)


df["sample_short"] = df["sample"].astype(str).str.extract(
    r"(Y\d{7})",
    expand=False
)

df = df[df["sample_short"].isin(SEX_MAP)].copy()

df["sex"] = df["sample_short"].map(SEX_MAP)


muller_order = [
    "Muller_A",
    "Muller_B",
    "Muller_C",
    "Muller_D",
    "Muller_E",
    "Muller_F"
]

df["muller"] = df["chrom"].astype(str).str.extract(
    r"(Muller_[A-F])",
    expand=False
)

df = df[df["muller"].isin(muller_order)].copy()

df["muller"] = pd.Categorical(
    df["muller"],
    categories=muller_order,
    ordered=True
)

sample_order = list(SEX_MAP.keys())

df["sample_short"] = pd.Categorical(
    df["sample_short"],
    categories=sample_order,
    ordered=True
)


df["normalized_mean_coverage"] = pd.to_numeric(
    df["normalized_mean_coverage"],
    errors="coerce"
)

df = df.dropna(
    subset=[
        "sample_short",
        "muller",
        "normalized_mean_coverage",
        "sex"
    ]
)

if df.empty:
    raise ValueError(
        "No valid coverage rows found. Check the "
        "sample names and input TSV columns."
    )

print("Samples included:")
print(df["sample_short"].value_counts().sort_index())


p = (
    ggplot(
        df,
        aes(
            x="sample_short",
            y="normalized_mean_coverage",
            color="sex"
        )
    )

    + geom_jitter(
        width=0.16,
        height=0,
        alpha=0.25,
        size=0.7
    )

    + facet_wrap(
        "~muller",
        ncol=3
    )

    + coord_cartesian(
        ylim=(0, 1.5)
    )

    + scale_color_manual(
        values={
            "female": "#D55E00",
            "male": "#0072B2"
        }
    )

    + labs(
        x="Sample",
        y="Normalized Mean Coverage",
        color="Sex",
        title="Coverage by Muller Element"
    )

    + theme_bw()

    + theme(
        figure_size=(16, 10),
        axis_text_x=element_text(
            rotation=45,
            ha="right",
            size=8
        ),
        axis_text_y=element_text(size=8),
        strip_text=element_text(size=9),
        legend_position="right"
    )
)

p.save(
    filename=output_plot,
    format="png",
    dpi=150,
    width=16,
    height=10,
    units="in",
    verbose=True
)
