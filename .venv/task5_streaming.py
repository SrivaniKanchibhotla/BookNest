import pandas as pd
import os

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Build an absolute path to the data file
File = os.path.join(SCRIPT_DIR, "data", "sales.csv")

CHUNK_SIZE = 10

def optimize_memory(df):
    before = df.memory_usage(deep=True).sum() / 1024

    # 1. FORCE Numeric conversion on columns that should be numbers
    if "item_price" in df.columns:
        df["item_price"] = pd.to_numeric(df["item_price"], errors="coerce")

    # 2. Downcast Floats
    for col in df.select_dtypes(include="float64").columns:
        df[col] = df[col].astype("float32")

    # 3. Downcast Integers
    for col in df.select_dtypes(include="int64").columns:
        df[col] = pd.to_numeric(df[col], downcast="integer")

    # 4. Handle actual text strings cleanly
    for col in df.select_dtypes(include=["object", "string"]).columns:
        if df[col].nunique() < len(df) * 0.5:
            df[col] = df[col].astype("category")
        else:
            df[col] = df[col].astype("str")

    after = df.memory_usage(deep=True).sum() / 1024
    return df, before, after

def read_in_chunks(filepath, chunksize):
    chunks=[]
    total_before =0
    total_after =0


    for i, chunk in enumerate(pd.read_csv(File,chunksize=CHUNK_SIZE)):
        print(f" processing chunk {i+1} -{len(chunk)} rows", end = " ->")
        chunk, before, after = optimize_memory(chunk)
        total_before += before
        total_after+= after

        print(f" {before:.1f} KB -> {after:.1f} KB")

        chunks.append(chunk)
    
    df =pd.concat(chunks, ignore_index= True)

    print(f"\n Total Memory Before :{total_before: .1f} KB")
    print(f" Total Memory After  :{total_after: .1f} KB")
    print(f"Total Saved         :{total_before - total_after: .1f} KB")

    return df

if __name__=="__main__":
    print(f"File Size: {os.path.getsize(File)/1024:.1f} KB\n")
    
    print(" ==== Reading in Chunks ====")
    df= read_in_chunks(File,CHUNK_SIZE)
    print(f" Total rows loaded :{len(df)}")
    print("\n === SAMPLe DATA ===")
    print(df.head(3))
    print("\n ==== Final DTYPES ====")
    print(df.dtypes)


#output

# (.venv) PS D:\BookNest> & d:/BookNest/.venv/Scripts/python.exe d:/BookNest/.venv/task5_streaming.py
# File Size: 1.0 KB

#  ==== Reading in Chunks ====
#  processing chunk 1 -10 rows -> 1.4 KB -> 1.0 KB
#  processing chunk 2 -10 rows -> 1.8 KB -> 1.3 KB
#  processing chunk 3 -10 rows -> 1.8 KB -> 1.3 KB
#  processing chunk 4 -2 rows -> 0.4 KB -> 0.4 KB

#  Total Memory Before : 5.5 KB
#  Total Memory After  : 4.0 KB
# Total Saved         : 1.5 KB
#  Total rows loaded :32

#  === SAMPLe DATA ===
#    order_id customer         item_name  item_price
# 0      5001    Arjun    Sourdough Loaf       330.0
# 1      5002    Kabir  Butter Croissant       170.0
# 2      5002    Kabir      Banana Bread       230.0

#  ==== Final DTYPES ====
# order_id        int16
# customer          str
# item_name         str
# item_price    float32
# dtype: object
# (.venv) PS D:\BookNest> 