def buildCountryList():
    """
    Llegeix el fitxer countries.csv i retorna una llista de diccionaris
    amb les dades de cada país.
    """
    file = open('./countries.csv', 'r', encoding='utf-8')
    dataset = file.read()
    file.close()
    
    dataset = dataset.replace('"Density\n(P/Km2)"', 'Density')
    
    filas = dataset.splitlines()
    encabezado, *registros = filas
    
    nomColumnas = [col.strip().strip('"') for col in encabezado.split(",")]
    
    countryData = []
    
    for fila in registros:
        if not fila.strip():  
            continue
            
        campoPais = fila.split(",")
        pais = {}
        
        for i, columna in enumerate(nomColumnas):
            if i < len(campoPais):
                dato = campoPais[i].strip().strip('"')
            else:
                dato = ""
            
            if columna == "GDP":
                dato = dato.replace("$", "").replace(" ", "").replace(",", "")
                try:
                    dato = int(dato) if dato else 0
                except ValueError:
                    dato = 0
                    
            elif columna == "Population":
                dato = dato.replace(",", "").replace(" ", "")
                try:
                    dato = int(dato) if dato else 0
                except ValueError:
                    dato = 0
                    
            elif columna == "Life expectancy":
                try:
                    dato = float(dato) if dato else 0.0
                except ValueError:
                    dato = 0.0
                    
            elif columna == "Land Area(Km2)":
                dato = dato.replace(",", "").replace(" ", "")
                try:
                    dato = int(dato) if dato else 0
                except ValueError:
                    dato = 0
            
            pais[columna] = dato
        
        countryData.append(pais)
    
    return countryData