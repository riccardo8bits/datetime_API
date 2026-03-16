from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/verificar-data/<dia>/<mes>/<ano>')
def verificar_data(dia, mes, ano):
    try:
        # Convert strings to integers
        dia = int(dia)
    mes = int(mes)
        ano = int(ano)
        # Simple validation
        if 1 <= dia <= 31 and 1 <= mes <= 12:
            return jsonify({
                'status': 'success',
                'message': f'The date {dia}/{mes}/{ano} is valid.'
            })
        else:
            return jsonify({
                'status': 'error',
                'message': 'Invalid day or month.'
            })
    except ValueError:
        return jsonify({
            'status': 'error',
            'message': 'Date parameters must be numbers.'
        })

if __name__ == '__main__':
    app.run(debug=True)