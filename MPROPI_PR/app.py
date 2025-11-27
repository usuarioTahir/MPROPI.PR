from flask import Flask, render_template, request
from world import buildCountryList

app = Flask(__name__)


paises = buildCountryList()

@app.route('/', methods=['GET', 'POST'])
def pagina1():
    """Pàgina 1: Seleccionar un país i mostrar les seves dades"""
    
    paisos = sorted(set([p['Country'] for p in paises if p['Country']]))
    dades_pais = None
    pais_seleccionat = None
    
    if request.method == 'POST':
        pais_seleccionat = request.form.get('pais')
        if pais_seleccionat:
            
            for pais in paises:
                if pais['Country'].lower() == pais_seleccionat.lower():
                    dades_pais = pais
                    break
    
    return render_template('pagina1.html', 
                         paisos=paisos, 
                         dades_pais=dades_pais,
                         pais_seleccionat=pais_seleccionat)

@app.route('/filtrar', methods=['GET', 'POST'])
def pagina2():
    """Pàgina 2: Filtrar països per variable i rang de valors"""
    paisos_filtrats = None
    error = None
    variable_sel = None
    minim = None
    maxim = None
    
    variables = {
        'GDP': 'GDP',
        'Population': 'Population',
        'Life expectancy': 'Life expectancy',
        'Land Area(Km2)': 'Land Area(Km2)'
    }
    
    if request.method == 'POST':
        variable_sel = request.form.get('variable')
        try:
            minim = float(request.form.get('minim', 0))
            maxim = float(request.form.get('maxim', 0))
            
            
            if minim > maxim:
                error = "El valor mínim no pot ser superior al valor màxim!"
            elif minim < 0 or maxim < 0:
                error = "Els valors no poden ser negatius!"
            else:
                
                paisos_filtrats = []
                for pais in paises:
                    valor = pais.get(variable_sel, 0)
                    
                    try:
                        valor = float(valor) if valor else 0
                    except:
                        valor = 0
                    
                    if minim <= valor <= maxim:
                        paisos_filtrats.append(pais['Country'])
                
                paisos_filtrats = sorted(set(paisos_filtrats))
                
                if len(paisos_filtrats) == 0:
                    error = f"No s'han trobat països amb {variable_sel} entre {minim} i {maxim}."
        
        except (ValueError, TypeError):
            error = "Si us plau, introdueix valors numèrics vàlids!"
    
    return render_template('pagina2.html', 
                         variables=variables,
                         paisos_filtrats=paisos_filtrats,
                         error=error,
                         variable_sel=variable_sel,
                         minim=minim,
                         maxim=maxim)

if __name__ == '__main__':
    print("Aplicació Flask - Projecte Final MPROPI")
    print("Accedeix a: http://127.0.0.1:5000/")
    app.run(debug=True)