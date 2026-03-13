def read_csv(file_path):
    import pandas as pd
    return pd.read_csv(file_path)

def read_json(file_path):
    import pandas as pd
    return pd.read_json(file_path)

def read_excel(file_path):
    import pandas as pd
    return pd.read_excel(file_path)

def read_sql(query, connection):
    import pandas as pd
    return pd.read_sql(query, connection)