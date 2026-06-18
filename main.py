from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

@app.route('/data')
def data():
    df = pd.DataFrame({
        'disease': ['Dengue', 'Flu'],
        'cases': [100, 50]
    })

    return jsonify(df.to_dict(orient='records'))

if __name__ == '__main__':
    app.run(debug=True)
