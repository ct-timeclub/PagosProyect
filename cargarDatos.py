class cargarDatos():
    def cargar():
        import pandas as pd
        #Cargar DB
        df = pd.read_csv("pagosCSV.csv")
        df['Fecha'] = df['Fecha'].fillna('')
        df['Notas'] = df['Notas'].fillna('')
        data = df.values.tolist()
        columns = df.columns.tolist()
        
        return data, columns