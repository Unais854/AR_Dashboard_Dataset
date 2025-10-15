import os
from flask import Flask, jsonify
from flask_cors import CORS
import pandas as pd

app = Flask(__name__)
CORS(app)

@app.route('/api/person-data')
def person_data():
    try:
        # Read the CSV file
        df = pd.read_csv("sales_data.csv")

        # Ensure required columns exist
        required_columns = {'person', 'month', 'salary'}
        if not required_columns.issubset(df.columns):
            return jsonify({'error': 'Missing required columns in CSV'}), 400

        # Build person-wise salary data
        data = {}
        for person in df['person'].unique():
            person_df = df[df['person'] == person]
            total_salary = int(person_df['salary'].sum())
            monthly = (
                person_df.groupby('month')['salary']
                .sum()
                .astype(int)
                .to_dict()
            )

            # Convert month keys to strings for JSON compatibility
            data[person] = {
                "total_salary": total_salary,
                "monthly": {str(k): v for k, v in monthly.items()}
            }

        return jsonify(data)

    except FileNotFoundError:
        return jsonify({'error': 'sales_data.csv file not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)

