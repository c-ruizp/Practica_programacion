import time
import pandas as pd
from nba_api.stats.endpoints import playergamelogs

# Define las temporadas que quieres descargar (formato 'YYYY-YY')
start_year = 1973
end_year = 2026

seasons = [f"{year}-{str(year+1)[-2:]}" for year in range(start_year, end_year)]
all_logs = []

print(f"Iniciando descarga de {len(seasons)} temporadas...")

for season in seasons:
    try:
        print(f"Descargando temporada {season}...")
        
        # Petición a la API para la temporada actual
        gamelog = playergamelogs.PlayerGameLogs(
            season_nullable=season,
            season_type_nullable='Regular Season'  # Cambia a 'Playoffs' si también los necesitas
        )
        
        # Convertir a DataFrame
        df_season = gamelog.get_data_frames()[0]
        all_logs.append(df_season)
        
        # Pausa de 1.5 segundos para evitar superar el rate limit de stats.nba.com
        time.sleep(1.5)
        
    except Exception as e:
        print(f"Error al descargar la temporada {season}: {e}")

# Concatenar todos los DataFrames en uno solo
if all_logs:
    full_df = pd.concat(all_logs, ignore_index=True)
    
    # Seleccionar y reordenar las columnas clave para el estudio de Pentagamis
    cols_of_interest = [
        'SEASON_YEAR', 'PLAYER_NAME', 'GAME_DATE', 'MATCHUP', 
        'PTS', 'REB', 'AST', 'STL', 'BLK', 'MIN'
    ]
    
    # Nos aseguramos de mantener todas las columnas útiles o filtrar las principales
    df_export = full_df[cols_of_interest]
    
    # Guardar en CSV
    output_filename = "nba_boxscores_pentagami.csv"
    df_export.to_csv(output_filename, index=False)
    
    print(f"\n¡Descarga completada con éxito!")
    print(f"Total de registros de partidos: {len(df_export)}")
    print(f"Archivo guardado como: {output_filename}")
else:
    print("No se pudo obtener ningún dato.")