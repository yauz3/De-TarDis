#!/usr/bin/env python3
"""
RRF rank aggregation for 5 UniProt-based CSV files.

Files:
1) 1_rank_aggregation_output_cleaned.csv
   - id   : uniprot_ac
   - rank : usual_rank

2) 2_rank_aggregation_output_3files_cleaned.csv
   - id   : uniprot_id
   - rank : usual_rank

3) 3_rrf_aggregation_5files_cleaned.csv
   - id   : uniprot_ac
   - rank : rank

4) 4_rrf_aggregation_target_effect_cleaned.csv
   - id   : uniprot_ac
   - rank : usual_rank

5) 5_safety_reranked_output.csv
   - id   : uniprot
   - rank : usual_rank

Output: rrf_aggregation_for_all_databases.csv
"""

import pandas as pd

# --------- user inputs ---------
F1 = "1_rank_aggregation_output_cleaned.csv"
F2 = "2_rank_aggregation_output_3files_cleaned.csv"
F3 = "3_rrf_aggregation_5files_cleaned.csv"
F4 = "4_rrf_aggregation_target_effect_cleaned.csv"
F5 = "5_safety_reranked_output.csv"

OUT = "rrf_aggregation_for_all_databases.csv"
K = 50  # RRF smoothing parameter


def rrf_from_rank(rank, k=K):
    """Return RRF contribution from a single rank value.
    rank: 1-based rank (int/float) or NaN
    """
    if pd.isna(rank):
        return 0.0
    return 1.0 / (k + float(rank))


def main():
    # 1) read
    df1 = pd.read_csv(F1)
    df2 = pd.read_csv(F2)
    df3 = pd.read_csv(F3)
    df4 = pd.read_csv(F4)
    df5 = pd.read_csv(F5)

    # 2) normalize to (uniprot_ac, rank_fX)

    # file 1
    df1 = df1[["uniprot_ac", "usual_rank"]].rename(
        columns={"usual_rank": "rank_f1"}
    )

    # file 2: uniprot_id -> uniprot_ac
    df2 = df2[["uniprot_id", "usual_rank"]].rename(
        columns={"uniprot_id": "uniprot_ac", "usual_rank": "rank_f2"}
    )

    # file 3: rank column is "rank"
    df3 = df3[["uniprot_ac", "usual_rank"]].rename(
        columns={"usual_rank": "rank_f3"}
    )

    # file 4
    df4 = df4[["uniprot_ac", "usual_rank"]].rename(
        columns={"usual_rank": "rank_f4"}
    )

    # file 5: uniprot -> uniprot_ac
    df5 = df5[["uniprot_ac", "usual_rank"]].rename(
        columns={"uniprot_ac": "uniprot_ac", "usual_rank": "rank_f5"}
    )

    # 3) outer merge
    df = pd.merge(df1, df2, on="uniprot_ac", how="outer")
    df = pd.merge(df, df3, on="uniprot_ac", how="outer")
    df = pd.merge(df, df4, on="uniprot_ac", how="outer")
    df = pd.merge(df, df5, on="uniprot_ac", how="outer")

    # 4) compute RRF scores
    score_cols = []
    for col in ["rank_f1", "rank_f2", "rank_f3", "rank_f4", "rank_f5"]:
        if col in df.columns:
            sc = col.replace("rank_", "score_")
            df[sc] = df[col].apply(lambda r: rrf_from_rank(r, K))
            score_cols.append(sc)

    # 5) total RRF
    df["rrf_score"] = df[score_cols].sum(axis=1)

    # 6) sort
    df = df.sort_values("rrf_score", ascending=False).reset_index(drop=True)

    # 7) save
    df.to_csv(OUT, index=False)
    print(f"Saved RRF aggregation to {OUT}")
    print(df.head(20))


if __name__ == "__main__":
    main()
