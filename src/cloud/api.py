from flask import Flask, request, jsonify
import pandas as pd
import numpy as np

app = Flask(__name__)

DATASET_PATH = 'path/to/your/dataset.csv'

def load_dataset():
    try:
        return pd.read_csv(DATASET_PATH)
    except FileNotFoundError:
        return pd.DataFrame(columns=['player_id', 'absorption', 'price'])

def save_dataset(df):
    df.to_csv(DATASET_PATH, index=False)

@app.route('/upload', methods=['POST'])
def upload_data():
    data = request.json
    df = load_dataset()
    new_entry = pd.DataFrame(data, index=[0])
    df = pd.concat([df, new_entry], ignore_index=True)
    
    if len(df) % 10 == 0:
        df = process_dataset(df)
    
    save_dataset(df)
    return jsonify({'message': 'Data uploaded successfully'}), 201

def process_dataset(df):
    df = df.sort_values(by='absorption', ascending=False).head(10)
    return df

@app.route('/dataset', methods=['GET'])
def get_dataset():
    df = load_dataset()
    return jsonify(df.to_dict(orient='records'))

if __name__ == '__main__':
    app.run(debug=True)