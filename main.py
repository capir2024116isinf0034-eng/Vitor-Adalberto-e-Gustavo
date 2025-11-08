from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def calcular_imc(peso, altura):
    """Calcula o IMC e retorna o valor e a classificação."""
    if altura > 0 and peso > 0:
        imc = peso / (altura ** 2)
        
        if imc < 18.5:
            classificacao = "Abaixo do peso"
        elif 18.5 <= imc < 25:
            classificacao = "Peso normal"
        elif 25 <= imc < 30:
            classificacao = "Sobrepeso"
        else:
            classificacao = "Obesidade"
        
        return round(imc, 2), classificacao
    else:
        return None, "Dados inválidos"


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            peso = float(request.form.get('peso'))
            altura = float(request.form.get('altura'))
        except (ValueError, TypeError):
            return redirect(url_for('index'))
        
        imc, classificacao = calcular_imc(peso, altura)
        
        if imc is not None:
            return redirect(url_for('resultado', imc=imc, classificacao=classificacao))
        else:
            return redirect(url_for('index'))
        
    return render_template('index.html', titulo='Calcular IMC')


@app.route('/resultado')
def resultado():
    imc = request.args.get('imc')
    classificacao = request.args.get('classificacao')
    
    return render_template('resultado.html', imc=imc, classificacao=classificacao, titulo='Resultado do IMC')


if __name__ == '__main__':
    app.run(debug=True)