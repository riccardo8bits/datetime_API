from flask import Flask, jsonify
import datetime

app = Flask(__name__)

@app.route('/verificar-data/<data>')
def verificar_data(data):

    data_convertida = (datetime.datetime.strptime(data, "%Y-%m-%d")).date()
    agora_now = (datetime.datetime.now()).date()
    agora_today = (datetime.datetime.now()).date()
    if data_convertida > agora_now:
        ver_situacao = f'Futuro {data_convertida}'

    elif data_convertida < agora_now:
        ver_situacao = f'Passado {data_convertida}'

    else:
        ver_situacao  = f'Presente {data_convertida}'




    tentar_diferenca_dia = (data_convertida  - agora_now)
    tentar_diferenca_mes = (data_convertida.month - agora_now.month)
    tentar_diferenca_ano = (data_convertida.year - agora_now.year)
    print(f'teste dia: {tentar_diferenca_dia}')
    print(f'teste mês: {tentar_diferenca_mes}')
    print(f'teste ano: {tentar_diferenca_ano}')



    return jsonify({
        "ver_situacao": ver_situacao,
        "dias": abs(tentar_diferenca_dia.days),
        "meses": abs(tentar_diferenca_mes),
        "ano": abs(tentar_diferenca_ano)
    },200)



if __name__ == "__main__":
    app.run(debug=True)