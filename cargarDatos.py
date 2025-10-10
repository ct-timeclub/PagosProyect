from oauth2client.service_account import ServiceAccountCredentials
import gspread

class cargarDatos():
    def cargar():
        import pandas as pd
        
        try: 
            scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
            creds = ServiceAccountCredentials.from_json_keyfile_name("archivo.json", scope)
            client = gspread.authorize(creds)
            HOJA_ID = "141MzPJyqVcsToQbpTjJsbVHB_sX5jfOZKoLciDPgm3o"
            
            # Abre la hoja
            sheet = client.open_by_key(HOJA_ID).sheet1  # Cambia por el ID real
            
            # Obtiene los datos
            data = sheet.get_all_records()
            df = pd.DataFrame(data)
            
            # Si quieres, limpia nulos
            df = df.fillna("")
        except:
            #Cargar DB
            df = pd.read_csv("pagosCSV.csv")
            df['Fecha'] = df['Fecha'].fillna('')
            df['Notas'] = df['Notas'].fillna('')
        
        data = df.values.tolist()
        columns = df.columns.tolist()
        return data, columns
    
    def obtener_sheet():
        scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
        creds = ServiceAccountCredentials.from_json_keyfile_name("archivo.json", scope)
        client = gspread.authorize(creds)
        HOJA_ID = "141MzPJyqVcsToQbpTjJsbVHB_sX5jfOZKoLciDPgm3o"
        sheet = client.open_by_key(HOJA_ID).sheet1
        return sheet