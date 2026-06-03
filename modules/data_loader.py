"""
data_loader.py
Loads, validates, and caches all CSV tables from ANY folder.
Auto-detects files by pattern matching. Flexible for any naming convention.
Updated to match actual professor column names.
"""

import pandas as pd
import streamlit as st
from pathlib import Path
import warnings
warnings.filterwarnings("ignore")


# Mapping of expected content types to common filename patterns
FILE_PATTERNS = {
    "products": ["product", "sku", "item", "master", "goods", "pharma_product"],
    "warehouses": ["warehouse", "facility", "center", "depot", "location", "wh_", "storage"],
    "customers": ["customer", "client", "buyer", "hospital", "pharmacy", "retail", "终端"],
    "orders": ["order", "purchase", "sales_order", "transaction", "booking"],
    "order_lines": ["order_line", "line_item", "order_detail", "item_line", "orderitem", "order_product"],
    "inventory_batches": ["inventory", "batch", "stock", "bin", "warehouse_stock", "storage_batch", "库存"],
    "terminal_inventory": ["terminal", "store_inventory", "retail_stock", "customer_inventory", "门店库存"],
    "historical_sales": ["historical", "history", "sales_hist", "daily_sales", "transaction_history", "sales_record", "历史销售"]
}


def discover_files(folder_path: str) -> dict:
    """Auto-discover CSV files in a folder and map them to expected types."""
    path = Path(folder_path)
    if not path.exists():
        return {k: None for k in FILE_PATTERNS.keys()}

    csv_files = list(path.glob("*.csv"))
    for subdir in path.iterdir():
        if subdir.is_dir():
            csv_files.extend(list(subdir.glob("*.csv")))

    discovered = {}
    used_files = set()

    for type_name, patterns in FILE_PATTERNS.items():
        matched_file = None
        for pattern in patterns:
            for csv_file in csv_files:
                if csv_file in used_files:
                    continue
                filename_lower = csv_file.name.lower()
                if pattern.lower() in filename_lower:
                    matched_file = csv_file
                    used_files.add(csv_file)
                    break
            if matched_file:
                break
        discovered[type_name] = matched_file

    return discovered


@st.cache_data(show_spinner=False)
def load_all_data(data_path: str = "data/small") -> dict:
    """
    Load all CSV files, auto-discover them, validate columns, and return as a dictionary.
    Handles professor's actual column names (which differ from expected schema).
    """
    discovered = discover_files(data_path)

    # Flexible schema: map expected logical names to possible actual column names
    # Each key is the logical name we use in code, value is a list of possible actual column names
    COLUMN_ALIASES = {
        "products": {
            "sku_id": ["sku_id", "sku", "product_id", "item_id"],
            "category": ["category", "product_category", "type", "sku_category"],
            "storage_temperature": ["storage_temperature", "temperature_zone", "temp_zone", "storage_zone"],
            "shelf_life_days": ["shelf_life_days", "shelf_life", "expiry_days"],
            "abc_class": ["abc_class", "abc_category", "velocity_class"]
        },
        "warehouses": {
            "warehouse_id": ["warehouse_id", "wh_id", "facility_id"],
            "province": ["province", "region", "state"],
            "city": ["city", "district"],
            "warehouse_type": ["warehouse_type", "type", "facility_type"],
            "total_bins": ["total_bins", "total_area_sqm", "max_capacity_units"],  # professor uses total_area_sqm
            "picker_headcount": ["picker_headcount", "active_pickers", "peak_picker_capacity"]
        },
        "customers": {
            "customer_id": ["customer_id", "client_id", "buyer_id"],
            "customer_type": ["customer_type", "client_type", "type"],
            "province": ["province", "region"],
            "city": ["city"],
            "order_frequency": ["order_frequency", "average_order_frequency_days", "order_freq"]
        },
        "orders": {
            "order_id": ["order_id", "order_number", "transaction_id"],
            "customer_id": ["customer_id", "client_id"],
            "warehouse_id": ["warehouse_id", "wh_id", "assigned_warehouse"],
            "order_datetime": ["order_datetime", "order_date", "order_timestamp", "created_at"],
            "priority_level": ["priority_level", "priority", "urgency"]
        },
        "order_lines": {
            "order_line_id": ["order_line_id", "line_id", "item_id"],
            "order_id": ["order_id", "order_number"],
            "sku_id": ["sku_id", "sku", "product_id"],
            "quantity_ordered": ["quantity_ordered", "quantity", "qty"]
        },
        "inventory_batches": {
            "warehouse_id": ["warehouse_id", "wh_id"],
            "bin_id": ["bin_id", "bin", "location_id"],
            "sku_id": ["sku_id", "sku"],
            "batch_id": ["batch_id", "batch"],
            "expiry_date": ["expiry_date", "expiration_date", "exp_date"],
            "available_qty": ["available_qty", "quantity_available", "qty_available", "stock_available"],
            "quality_status": ["quality_status", "status", "condition"]
        },
        "terminal_inventory": {
            "customer_id": ["customer_id", "client_id"],
            "sku_id": ["sku_id", "sku"],
            "on_hand_units": ["on_hand_units", "on_hand", "stock_level"],
            "days_of_supply": ["days_of_supply", "dos", "supply_days"]
        },
        "historical_sales": {
            "date": ["date", "sales_date", "transaction_date"],
            "sku_id": ["sku_id", "sku"],
            "customer_id": ["customer_id", "client_id"],
            "units_sold": ["units_sold", "quantity", "qty_sold"],
            "stockout_flag": ["stockout_flag", "stockout", "out_of_stock"]
        }
    }

    data = {}
    missing_files = []

    for type_name, filepath in discovered.items():
        if filepath is None:
            missing_files.append(type_name)
            continue

        try:
            df = pd.read_csv(filepath)
        except Exception as e:
            st.error(f"❌ Failed to load {filepath.name}: {e}")
            continue

        # Map actual columns to logical names
        aliases = COLUMN_ALIASES.get(type_name, {})
        column_mapping = {}

        for logical_name, possible_names in aliases.items():
            for actual_col in df.columns:
                if actual_col.lower() in [p.lower() for p in possible_names]:
                    column_mapping[actual_col] = logical_name
                    break

        # Rename columns to logical names
        df = df.rename(columns=column_mapping)

        # Check which logical columns we still don't have
        expected_logical = list(aliases.keys())
        missing_logical = [col for col in expected_logical if col not in df.columns]

        if missing_logical:
            st.warning(f"⚠️ {filepath.name} ({type_name}) missing logical columns: {missing_logical}")
            st.caption(f"   Available raw columns: {list(df.columns)}")

        # Parse dates
        if "order_datetime" in df.columns and type_name == "orders":
            df["order_datetime"] = pd.to_datetime(df["order_datetime"], errors="coerce")
        if "expiry_date" in df.columns and type_name == "inventory_batches":
            df["expiry_date"] = pd.to_datetime(df["expiry_date"], errors="coerce")
            df["days_to_expiry"] = (df["expiry_date"] - pd.Timestamp.now()).dt.days
        if "date" in df.columns and type_name == "historical_sales":
            df["date"] = pd.to_datetime(df["date"], errors="coerce")

        data[type_name] = df
        # st.success(f"✅ Loaded {filepath.name} → {type_name} ({len(df):,} rows)")

    if missing_files:
        st.error(f"❌ Missing files for: {', '.join(missing_files)}")
        st.info(f"📁 Searched in: {Path(data_path).absolute()}")
        all_csvs = list(Path(data_path).glob("*.csv"))
        for subdir in Path(data_path).iterdir():
            if subdir.is_dir():
                all_csvs.extend(list(subdir.glob("*.csv")))
        if all_csvs:
            st.info(f"🔍 Found CSVs: {[f.name for f in all_csvs]}")
        else:
            st.info("🔍 No CSVs found in this folder or subdirectories")

    # Merge orders + order_lines
    if "orders" in data and "order_lines" in data:
        merged = data["orders"].merge(data["order_lines"], on="order_id", how="left")

        # Merge product attributes if available
        if "products" in data:
            product_cols = ["sku_id", "storage_temperature", "shelf_life_days", "abc_class"]
            available_product_cols = [c for c in product_cols if c in data["products"].columns]
            if available_product_cols:
                merged = merged.merge(data["products"][available_product_cols], on="sku_id", how="left")

        data["orders_merged"] = merged

    return data


def get_crisis_metrics(data: dict) -> dict:
    """Calculate 'before AI' chaos metrics."""
    orders_merged = data.get("orders_merged", pd.DataFrame())
    warehouses = data.get("warehouses", pd.DataFrame())

    if orders_merged.empty:
        return {}

    total_orders = orders_merged["order_id"].nunique()
    total_lines = len(orders_merged)
    avg_skus_per_order = orders_merged.groupby("order_id")["sku_id"].nunique().mean()

    # Temperature fragmentation
    if "storage_temperature" in orders_merged.columns:
        temp_zones_per_order = orders_merged.groupby("order_id")["storage_temperature"].nunique()
        cold_chain_orders = (temp_zones_per_order > 1).sum()
    else:
        cold_chain_orders = 0

    # Estimated labor hours
    est_labor_hours = (total_lines * 2) / 60
    picker_count = 50
    if not warehouses.empty and "picker_headcount" in warehouses.columns:
        picker_count = warehouses["picker_headcount"].sum()
    elif not warehouses.empty and "active_pickers" in warehouses.columns:
        picker_count = warehouses["active_pickers"].sum()

    labor_utilization = est_labor_hours / (picker_count * 8)

    baseline_error_rate = 0.0035
    est_errors = int(total_lines * baseline_error_rate)

    return {
        "total_orders": total_orders,
        "total_lines": total_lines,
        "avg_skus_per_order": round(avg_skus_per_order, 1) if pd.notna(avg_skus_per_order) else 0,
        "cold_chain_fragmented_orders": cold_chain_orders,
        "est_labor_hours": round(est_labor_hours, 0),
        "labor_utilization": round(labor_utilization * 100, 0),
        "baseline_error_rate": baseline_error_rate,
        "est_errors": est_errors,
        "picker_count": picker_count
    }


def get_warehouse_summary(data: dict) -> pd.DataFrame:
    """Summary stats per warehouse."""
    orders_merged = data.get("orders_merged", pd.DataFrame())
    warehouses = data.get("warehouses", pd.DataFrame())

    if orders_merged.empty or warehouses.empty:
        return pd.DataFrame()

    summary = orders_merged.groupby("warehouse_id").agg(
        order_count=("order_id", "nunique"),
        line_count=("order_line_id", "count"),
        sku_count=("sku_id", "nunique"),
        cold_chain_lines=("storage_temperature", lambda x: (x.isin(["cold", "frozen"])).sum())
    ).reset_index()

    wh_cols = ["warehouse_id", "province", "city", "warehouse_type"]
    available_wh_cols = [c for c in wh_cols if c in warehouses.columns]
    if available_wh_cols:
        summary = summary.merge(warehouses[available_wh_cols], on="warehouse_id", how="left")

    return summary
