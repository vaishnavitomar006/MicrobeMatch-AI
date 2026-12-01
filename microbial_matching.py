import os
import pandas as pd


# ==========================================
# DATABASE FOLDER
# ==========================================

DATA_FOLDER = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "data"
)


# ==========================================
# LOAD DATABASE
# Automatically detects CSV separators
# ==========================================

def load_database(filename):

    file_path = os.path.join(DATA_FOLDER, filename)

    if not os.path.exists(file_path):
        print("Database file not found:", filename)
        return pd.DataFrame()

    try:
        df = pd.read_csv(
            file_path,
            sep=None,
            engine="python",
            encoding="utf-8-sig"
        )

        df.columns = df.columns.astype(str).str.strip()

        return df

    except Exception as error:
        print("Database loading error:", error)
        return pd.DataFrame()


# ==========================================
# HELPER FUNCTION
# ==========================================

def clean_column(df, column):

    if column in df.columns:
        return (
            df[column]
            .fillna("")
            .astype(str)
            .str.strip()
        )

    return pd.Series("", index=df.index)


# ==========================================
# MICROBIAL MATCHING ENGINE
# ==========================================

def find_microbes(pollutant):

    pollutant = str(pollutant).strip()

    if not pollutant:
        return None

    biorempp = load_database("biorempp_db.csv")
    hadeg = load_database("hadeg_db.csv")
    kegg = load_database("kegg_degradation_db.csv")

    if biorempp.empty:
        return None

    # --------------------------------------
    # STEP 1: Search pollutant
    # --------------------------------------

    if "compoundname" not in biorempp.columns:
        return None

    biorempp["compoundname"] = clean_column(
        biorempp, "compoundname"
    )

    exact_matches = biorempp[
        biorempp["compoundname"].str.lower() == pollutant.lower()
    ]

    if not exact_matches.empty:
        pollutant_records = exact_matches.copy()
        match_type = "Exact Match"

    else:
        partial_matches = biorempp[
            biorempp["compoundname"].str.contains(
                pollutant,
                case=False,
                na=False,
                regex=False
            )
        ]

        pollutant_records = partial_matches.copy()
        match_type = "Partial Match"

    if pollutant_records.empty:
        return {
            "pollutant": pollutant_records,
            "genes": pd.DataFrame(),
            "pathways": pd.DataFrame(),
            "enzymes": pd.DataFrame(),
            "evidence": {
                "Pollutant Records": 0,
                "Gene Records": 0,
                "Pathway Records": 0,
                "Enzyme Records": 0,
                "Matching Method": "No Match"
            },
            "match_type": "No Match"
        }

    # --------------------------------------
    # STEP 2: Extract gene information
    # --------------------------------------

    genes = pd.DataFrame()

    if not hadeg.empty and "genesymbol" in pollutant_records.columns:

        gene_symbols = (
            clean_column(pollutant_records, "genesymbol")
            .str.lower()
        )

        if "Gene" in hadeg.columns:

            hadeg["Gene"] = clean_column(hadeg, "Gene")

            genes = hadeg[
                hadeg["Gene"].str.lower().isin(
                    gene_symbols[gene_symbols != ""]
                )
            ].copy()

    # Also match using KEGG Orthology identifiers.

    if (
        not hadeg.empty
        and "ko" in pollutant_records.columns
        and "ko" in hadeg.columns
    ):

        pollutant_ko = (
            clean_column(pollutant_records, "ko")
            .str.lower()
        )

        hadeg_ko = clean_column(hadeg, "ko").str.lower()

        ko_matches = hadeg[
            hadeg_ko.isin(pollutant_ko[pollutant_ko != ""])
        ]

        genes = pd.concat(
            [genes, ko_matches],
            ignore_index=True
        ).drop_duplicates()

    # --------------------------------------
    # STEP 3: Extract degradation pathways
    # --------------------------------------

    pathways = pd.DataFrame()

    if not kegg.empty and "ko" in pollutant_records.columns:

        if "ko" in kegg.columns:

            pollutant_ko = (
                clean_column(pollutant_records, "ko")
                .str.lower()
            )

            kegg_ko = clean_column(kegg, "ko").str.lower()

            pathways = kegg[
                kegg_ko.isin(
                    pollutant_ko[pollutant_ko != ""]
                )
            ].copy()

    # --------------------------------------
    # STEP 4: Extract enzyme information
    # --------------------------------------

    enzyme_columns = [
        column for column in [
            "genesymbol",
            "genename",
            "enzyme_activity"
        ]
        if column in pollutant_records.columns
    ]

    enzymes = pollutant_records[
        enzyme_columns
    ].copy()

    if not enzymes.empty:
        enzymes = enzymes.drop_duplicates()

    # --------------------------------------
    # STEP 5: Evidence summary
    # --------------------------------------

    evidence = {
        "Pollutant Records": len(pollutant_records),
        "Gene Records": len(genes),
        "Pathway Records": len(pathways),
        "Enzyme Records": len(enzymes),
        "Matching Method": match_type
    }

    return {
        "pollutant": pollutant_records,
        "genes": genes,
        "pathways": pathways,
        "enzymes": enzymes,
        "evidence": evidence,
        "match_type": match_type
    }


# ==========================================
# MICROBIAL CONSORTIUM DATABASE
# ==========================================

def find_consortia(pollutant):

    pollutant = str(pollutant).strip()

    if not pollutant:
        return pd.DataFrame()

    df = load_database("microbial_consortia.csv")

    if df.empty:
        return pd.DataFrame()

    if "Pollutant" not in df.columns:
        print("Pollutant column not found in consortium database.")
        return pd.DataFrame()

    df["Pollutant"] = clean_column(df, "Pollutant")

    # First try exact matching.

    results = df[
        df["Pollutant"].str.lower() == pollutant.lower()
    ].copy()

    # If no exact match, try partial matching.

    if results.empty:

        results = df[
            df["Pollutant"].str.contains(
                pollutant,
                case=False,
                na=False,
                regex=False
            )
        ].copy()

    return results.reset_index(drop=True)
