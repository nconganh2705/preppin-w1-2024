import pandas as pd
from pathlib import Path
data_dir = Path(r"D:\Data Analysis")
input_path = data_dir / "PD 2024 Wk 1 Input.csv"
df_raw = pd.read_csv(input_path)
flight_parts = df_raw["Flight Details"].str.split("//", expand=True)
route_parts = flight_parts[2].str.split("-", expand=True)
df_clean = pd.DataFrame ({
    "Date": pd.to_datetime(flight_parts[0], format="%Y-%m-%d").dt.date,
    "Flight Number": flight_parts[1],
    "From": route_parts[0],
    "To": route_parts[1],
    "Class": flight_parts[3],
    "Price": flight_parts[4].astype(float),
    "Flow Card?": df_raw["Flow Card?"].map({1: "Yes", 0: "No"}),
    "Bags Checked": df_raw["Bags Checked"].astype(int),
    "Meal Type": df_raw["Meal Type"]
})
df_flow_card = df_clean[df_clean["Flow Card?"] == "Yes"].copy()
df_non_flow_card = df_clean[df_clean["Flow Card?"] == "No"].copy()
df_flow_card_out = df_flow_card.copy()
df_flow_card_out["Date"] = pd.to_datetime(df_flow_card_out["Date"]).dt.strftime("%d/%m/%Y")
df_flow_card_out.to_csv(data_dir / "Result Flow Card.csv", index=False)

df_non_flow_card_out = df_non_flow_card.copy()
df_non_flow_card_out["Date"] = pd.to_datetime(df_non_flow_card_out["Date"]).dt.strftime("%d/%m/%Y")
df_non_flow_card_out.to_csv(data_dir / "Result Non-Flow Card.csv", index=False)

print("Đã xuất xong vào:", data_dir)
print("Flow Card rows:", len(df_flow_card))         # 1883
print("Non-Flow Card rows:", len(df_non_flow_card)) # 1895
