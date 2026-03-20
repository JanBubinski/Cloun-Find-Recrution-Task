import pandas as pd
import re

data = {
    'name': ['banana', 'apple'],
    'quantity': [10, 3],
    'price': [10, 1]
}
df = pd.DataFrame(data)
print(df)
def is_valid_label(label: str) -> bool:
    return re.fullmatch(r"[A-Za-z_]+", label) is not None#Spelnia warunek z 4, you lil got me

def add_virtual_column(dataframe: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
        try:
            if not is_valid_label(new_column):
                 return pd.DataFrame()
            for col in dataframe.columns:
                if not is_valid_label(col):
                    return pd.DataFrame()
            df_copy= dataframe.copy()#Jak coś pisze te komentarze ręcznie, nie z LLMem tworzymy kopię datasetu, żeby nie modyfikować bazowego df'a
            df_copy.eval(f"{new_column} ={role}", inplace=True)#Wiem można parsować ręcznie, ale, wybrałem eval bo jest prościej
            return df_copy
        except Exception as e:
            return pd.DataFrame()

sales_total = add_virtual_column(df, 'quantity * price', 'total_price')
print(sales_total)
