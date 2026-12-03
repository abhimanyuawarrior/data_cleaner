import pandas as pd

#BY Satyam Dubey
def transform_data(df, auto_repair=True):
    """
    Remove exact duplicate rows and handle missing values.

    Parameters
    ----------
    df : pandas.DataFrame
        Dataset to clean.
    auto_repair : bool, default=True
        If True, apply repairs. If False, only report detected issues.

    Returns
    -------
    tuple[pandas.DataFrame, list[dict]]
        Cleaned (or unchanged) DataFrame and a list of cleaning actions.
    """
    out = df.copy()
    actions = []

    # Check and optionally remove exact duplicate rows.
    dup = int(out.duplicated().sum())

    if dup and auto_repair:
        out = out.drop_duplicates()
        actions.append({
            "action": "Remove exact duplicate rows",
            "affected": dup,
            "status": "applied",
        })
    else:
        actions.append({
            "action": "Duplicate row check",
            "affected": dup,
            "status": "reported",
        })

    # Fill missing values in numerical columns with the column median.
    for col in out.select_dtypes(include="number").columns:
        missing = int(out[col].isna().sum())

        if missing and auto_repair:
            median = out[col].median()
            if pd.notna(median):
                out[col] = out[col].fillna(median)
                actions.append({
                    "action": f"Fill missing {col} with median",
                    "affected": missing,
                    "status": "applied",
                })
        elif missing:
            actions.append({
                "action": f"Missing values in {col}",
                "affected": missing,
                "status": "reported",
            })

    # Fill missing values in non-numerical columns with "Unknown".
    for col in out.select_dtypes(exclude="number").columns:
        missing = int(out[col].isna().sum())

        if missing and auto_repair:
            out[col] = out[col].fillna("Unknown")
            actions.append({
                "action": f"Fill missing {col} with Unknown",
                "affected": missing,
                "status": "applied",
            })
        elif missing:
            actions.append({
                "action": f"Missing values in {col}",
                "affected": missing,
                "status": "reported",
            })

    actions.append({
        "action": "Rows after ETL",
        "affected": len(out),
        "status": "complete",
    })

    return out, actions
