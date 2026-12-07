from archivos import cargar_dataset_completo, registrar_historial, guardar_resultados_csv
from analisis import buscar_por_texto, calcular_estadisticas_streams, comparar_artistas

# Cargamos el dataset completo para esta entrega
ruta_archivo = "Dataset_spotify.csv"
lista_canciones = cargar_dataset_completo(ruta_archivo)

def mostrar_menu():
    print("\n==========================================")
    print("   DATALAB SPOTIFY    ")
    print("==========================================")
    print("1. Buscar canciones por texto (Título/Artista)")
    print("2. Ver estadísticas de Streams (Máx, Mín, Promedio)")
    print("3. Comparar dos artistas (Funcionalidad Opcional)")
    print("4. Salir")

def ejecutar_programa():
    if not lista_canciones:
        print("[-] No se pudieron cargar los datos. Revisa el archivo CSV.")
        return

    while True:
        mostrar_menu()
        opcion = input("\nElige una opción (1-4): ").strip()
        
        if opcion == "1":
            termino = input("Ingresa el término a buscar (artista o canción): ")
            resultados = buscar_por_texto(lista_canciones, termino)
            
            print(f"\n[+] Se encontraron {len(resultados)} registros para '{termino}'.")
            for r in resultados[:5]:
                print(f" - {r.get('title')} de {r.get('artist')} (Streams: {r.get('streams')})")
            
            if len(resultados) > 5:
                print(f" (... y {len(resultados) - 5} resultados más)")
            
            registrar_historial(termino, len(resultados))
            
            guardar = input("\n¿Deseas guardar estos resultados en un archivo CSV? (s/n): ").strip().lower()
            if guardar == 's':
                nombre_salida = input("Ingresa el nombre del archivo (ej: resultados.csv): ").strip()
                guardar_resultados_csv(nombre_salida, resultados)
            
        elif opcion == "2":
            print("\nCalculando estadísticas de Streams...")
            stats = calcular_estadisticas_streams(lista_canciones)
            print(f"📊 Total de canciones analizadas: {stats['total_registros']}")
            print(f"🔥 Canción con MÁS streams: {stats['max_cancion']} ({stats['max_valor']:,} streams)")
            print(f"❄️ Canción con MENOS streams: {stats['min_cancion']} ({stats['min_valor']:,} streams)")
            print(f"📈 Promedio de streams: {stats['promedio']:,.2f}")
            
            registrar_historial("Estadísticas de Streams", stats['total_registros'])
            
        elif opcion == "3":
            print("\n--- COMPARACIÓN DE ARTISTAS ---")
            art1 = input("Ingresa el nombre del primer artista (ej: Bad Bunny): ")
            art2 = input("Ingresa el nombre del segundo artista (ej: Shakira): ")
            
            comparacion = comparar_artistas(lista_canciones, art1, art2)
            
            print(f"\n📊 Resultados de la comparación:")
            print(f"• {comparacion['art1_nombre']}:")
            print(f"  - Registros encontrados: {comparacion['art1_stats']['cantidad']}")
            print(f"  - Promedio de streams: {comparacion['art1_stats']['promedio']:,.2f}")
            
            print(f"• {comparacion['art2_nombre']}:")
            print(f"  - Registros encontrados: {comparacion['art2_stats']['cantidad']}")
            print(f"  - Promedio de streams: {comparacion['art2_stats']['promedio']:,.2f}")
            
            registrar_historial(f"Comparación: {art1} vs {art2}", 2)
            
        elif opcion == "4":
            print("\n¡Gracias por usar DataLab Spotify! Saliendo...")
            break
        else:
            print("[-] Opción no válida. Por favor, elige entre 1 y 4.")

if __name__ == "__main__":
    ejecutar_programa()
