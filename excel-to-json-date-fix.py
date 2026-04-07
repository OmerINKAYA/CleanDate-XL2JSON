import pandas as pd

TR_MONTHS = {
    "Ocak": "01", "Şubat": "02", "Mart": "03", "Nisan": "04",
    "Mayıs": "05", "Haziran": "06", "Temmuz": "07", "Ağustos": "08",
    "Eylül": "09", "Ekim": "10", "Kasım": "11", "Aralık": "12"
}

def clean_date(value):
    if pd.api.types.is_datetime64_any_dtype(type(value)):
        return value
    
    if isinstance(value, str):
        temp_value = value.strip().lstrip("'")
        for tr_month, month_num in TR_MONTHS.items():
            if tr_month in temp_value:
                temp_value = temp_value.replace(tr_month, f" {month_num} ")
                temp_value = " ".join(temp_value.split())
                return pd.to_datetime(temp_value, format='%d %m %Y', errors='coerce')
    
    if isinstance(value, (int, float)):
        return pd.to_datetime(value, unit='D', origin='1899-12-30')

    return pd.to_datetime(value, errors='coerce')

def excel_to_json_v2(input_file, output_file):
    df = pd.read_excel(input_file)

    for col in df.columns:
        if "tarih" in col.lower() or "date" in col.lower():
            df[col] = df[col].apply(clean_date)

            df[col] = df[col].dt.strftime('%Y-%m-%d')

    df.to_json(output_file, orient='records', force_ascii=False, indent=4)
    print(f"Vınnn: {output_file}")

excel_to_json_v2('excel.xlsx', 'output.json')