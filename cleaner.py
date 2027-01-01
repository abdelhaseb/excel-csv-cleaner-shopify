import sys, pandas as pd

def clean(inp, out):
    df = pd.read_csv(inp, dtype=str).fillna("")
    df.columns = [c.strip().lower() for c in df.columns]
    for c in df.columns:
        df[c] = df[c].str.strip()
    df = df.drop_duplicates(subset=["title"], keep="first")
    df["price"] = df["price"].str.replace(r"[^0-9.]", "", regex=True)
    shopify = pd.DataFrame({
        "Handle": df["title"].str.lower().str.replace(r"[^a-z0-9]+", "-", regex=True).str.strip("-"),
        "Title": df["title"], "Variant Price": df["price"], "Status": "active",
    })
    shopify.to_csv(out, index=False)
    print(f"Wrote {len(shopify)} rows to {out}")

if __name__ == "__main__":
    clean(sys.argv[1] if len(sys.argv) > 1 else "sample.csv", sys.argv[2] if len(sys.argv) > 2 else "shopify.csv")
