import os
import pandas as pd


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)

    if not os.path.exists(path):
        return pd.DataFrame()

    try:
        return pd.read_csv(
            path,
            sep=None,
            engine="python",
            encoding="utf-8-sig"
        )
    except Exception:
        return pd.DataFrame()


def assess_dumping_yard(
    pollutants,
    microorganisms,
    ph,
    temperature,
    moisture,
    concentration
):
    """
    Compare site inputs with available pollutant and
    published consortium records.

    This is a preliminary evidence-matching tool,
    not a validated field recommendation.
    """

    consortium_db = load_csv("microbial_consortia.csv")
    biorempp = load_csv("biorempp_db.csv")
    hadeg = load_csv("hadeg_db.csv")
    kegg = load_csv("kegg_degradation_db.csv")

    results = []
    pollutant_evidence = []

    pollutant_list = [
        x.strip() for x in pollutants.split(",") if x.strip()
    ]

    organism_list = [
        x.strip().lower()
        for x in microorganisms.split(",")
        if x.strip()
    ]

    for pollutant in pollutant_list:

        # ---------------------------------
        # Pollutant database evidence
        # ---------------------------------

        pollutant_records = pd.DataFrame()

        if not biorempp.empty and "compoundname" in biorempp.columns:

            pollutant_records = biorempp[
                biorempp["compoundname"]
                .fillna("")
                .astype(str)
                .str.contains(
                    pollutant,
                    case=False,
                    regex=False
                )
            ]

        pollutant_evidence.append({
            "Pollutant": pollutant,
            "BioRemPP Records": len(pollutant_records)
        })

        # ---------------------------------
        # Published consortium matching
        # ---------------------------------

        if consortium_db.empty:
            continue

        if "Pollutant" not in consortium_db.columns:
            continue

        matched = consortium_db[
            consortium_db["Pollutant"]
            .fillna("")
            .astype(str)
            .str.contains(
                pollutant,
                case=False,
                regex=False
            )
        ].copy()

        for _, row in matched.iterrows():

            score = 60
            reasons = ["Pollutant matched with a published consortium record"]

            # pH comparison
            try:
                study_ph = float(row["pH"])

                if abs(ph - study_ph) <= 1:
                    score += 15
                    reasons.append("Site pH is close to the study pH")
                else:
                    reasons.append("Site pH differs from the study pH")

            except (ValueError, TypeError, KeyError):
                reasons.append("Study pH information unavailable")

            # Temperature comparison
            try:
                study_temp = float(row["Temperature_C"])

                if abs(temperature - study_temp) <= 5:
                    score += 10
                    reasons.append(
                        "Site temperature is close to the study temperature"
                    )
                else:
                    reasons.append(
                        "Site temperature differs from the study temperature"
                    )

            except (ValueError, TypeError, KeyError):
                reasons.append("Study temperature unavailable")

            # Concentration comparison
            try:
                study_conc = float(row["Concentration_mg_L"])

                if concentration > 0 and study_conc > 0:
                    ratio = concentration / study_conc

                    if 0.5 <= ratio <= 2:
                        score += 10
                        reasons.append(
                            "Concentration is within approximately twofold "
                            "of the reported study value"
                        )
                    else:
                        reasons.append(
                            "Concentration differs from the study value"
                        )

            except (ValueError, TypeError, KeyError):
                reasons.append("Study concentration unavailable")

            # Compare user-entered organisms with recorded consortium names.
            study_organisms = str(
                row.get("Microorganisms", "")
            ).lower()

            organism_matches = [
                organism for organism in organism_list
                if organism and organism in study_organisms
            ]

            if organism_matches:
                score += 5
                reasons.append(
                    "One or more entered organism names occur in this "
                    "published consortium record"
                )
            elif organism_list:
                reasons.append(
                    "No direct name overlap with the recorded consortium"
                )

            score = min(score, 100)

            results.append({
                "Pollutant": pollutant,
                "Consortium ID": row.get("Consortium_ID", ""),
                "Published Microorganisms": row.get("Microorganisms", ""),
                "Evidence Type": row.get("Evidence_Type", ""),
                "Reported Degradation (%)": row.get(
                    "Degradation_Percentage", ""
                ),
                "Study Duration (hours)": row.get("Duration_Hours", ""),
                "Study pH": row.get("pH", ""),
                "Study Temperature (°C)": row.get("Temperature_C", ""),
                "Comparison Score": score,
                "Comparison Notes": "; ".join(reasons),
                "Research Reference": row.get("Reference", ""),
                "DOI": row.get("DOI", ""),
                "Research Title": row.get("Research_Title", ""),
                "Evidence Notes": row.get("Evidence_Notes", "")
            })

    results_df = pd.DataFrame(results)

    if not results_df.empty:
        results_df = results_df.sort_values(
            "Comparison Score",
            ascending=False
        ).reset_index(drop=True)

    return {
        "consortia": results_df,
        "pollutant_evidence": pd.DataFrame(pollutant_evidence),
        "gene_database_rows": len(hadeg),
        "pathway_database_rows": len(kegg)
    }