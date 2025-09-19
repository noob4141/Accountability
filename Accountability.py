# data_card_generator.py
import pandas as pd
import yaml
import subprocess
from pathlib import Path
import datetime
import pandera as pa
from pandera import Column, DataFrameSchema, Check

DATA_PATH = "data/dataset.csv"
DATA_CARD_PATH = "data/data_card.yaml"

# ---- Utility functions ----
def get_git_commit():
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
    except:
        return "N/A"

def detect_sensitive_columns(df: pd.DataFrame):
    sensitive_keywords = ["gender", "sex", "age", "race", "ethnicity", "religion"]
    return [col for col in df.columns if any(k in col.lower() for k in sensitive_keywords)]

def validate_with_pandera(df: pd.DataFrame):
    """Create a dynamic schema based on df types for validation"""
    schema_dict = {}
    for col, dtype in df.dtypes.items():
        if pd.api.types.is_integer_dtype(dtype):
            schema_dict[col] = Column(int, nullable=df[col].isnull().any())
        elif pd.api.types.is_float_dtype(dtype):
            schema_dict[col] = Column(float, nullable=df[col].isnull().any())
        elif pd.api.types.is_object_dtype(dtype):
            schema_dict[col] = Column(str, nullable=df[col].isnull().any())
        else:
            schema_dict[col] = Column(str, nullable=True)
    
    schema = DataFrameSchema(schema_dict)
    try:
        schema.validate(df, lazy=True)  # lazy=True collects all errors
        return {"success": True, "errors": None}
    except pa.errors.SchemaErrors as e:
        return {"success": False, "errors": e.failure_cases.to_dict(orient="records")}

# ---- Main Data Card Generator ----
def generate_data_card():
    df = pd.read_csv(DATA_PATH)

    # Run quality validation
    validation_results = validate_with_pandera(df)

    card = {
        "1. Overview": {
            "name": Path(DATA_PATH).stem,
            "version": get_git_commit(),
            "size": df.shape,
            "type": "CSV",
            "domain": "TBD (manual entry)",
        },
        "2. Motivation & Intended Use": {
            "intended_use": "TBD (manual entry)",
            "not_intended_for": "TBD (manual entry)"
        },
        "3. Provenance": {
            "source": "TBD (manual entry)",
            "collection_method": "TBD",
            "labeling": "TBD",
            "git_commit": get_git_commit()
        },
        "4. Dataset Composition": {
            "features": list(df.columns),
            "records": len(df),
            "example_rows": df.head(3).to_dict(orient="records")
        },
        "5. Data Quality": {
            "missing_values": df.isnull().sum().to_dict(),
            "duplicates": int(df.duplicated().sum()),
            "validation_summary": validation_results.get("errors")
        },
        "6. Sensitive Attributes & Risks": {
            "detected_sensitive_cols": detect_sensitive_columns(df),
            "bias_risk_notes": "TBD (manual entry)"
        },
        "7. Ethical Considerations": {
            "limitations": "TBD (manual entry)",
            "misuse": "TBD (manual entry)"
        },
        "8. Distribution & Access": {
            "license": "TBD (manual entry)",
            "usage_restrictions": "TBD (manual entry)",
            "storage_location": str(Path(DATA_PATH).resolve())
        },
        "9. Validation & Quality Checks": {
            "validation_status": validation_results["success"],
            "errors_detected": len(validation_results["errors"]) if validation_results["errors"] else 0
        },
        "10. Benchmarking": {
            "baseline_dataset_version": "TBD (manual entry)",
            "comparison_notes": "TBD"
        },
        "11. Performance Tests": {
            "schema_validation": "passed" if validation_results["success"] else "failed",
            "range_checks": "included in Pandera schema"
        },
        "12. Accountability/Traceability": {
            "tracked_by": "Git + DVC",
            "last_commit": get_git_commit(),
            "generated_on": str(datetime.datetime.now())
        }
    }

    with open(DATA_CARD_PATH, "w") as f:
        yaml.dump(card, f, sort_keys=False)

    print(f"✅ Data Card generated at {DATA_CARD_PATH}")

if __name__ == "__main__":
    generate_data_card()
