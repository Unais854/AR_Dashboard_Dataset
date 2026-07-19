# AR Dashboard Backend

A Flask-based backend application designed to process and serve sales and salary dataset metrics. This service parses source records to expose clean, structured JSON endpoints for frontend analytics dashboards.

## 🚀 Features

*   **Data Aggregation:** Dynamically groups historical data from `sales_data.csv` to calculate cumulative totals and monthly performance metrics per person.
*   **REST API Endpoint:** Exposes a CORS-enabled JSON endpoint (`/api/person-data`) for easy integration with frontend dashboard charts.
*   **Production Ready:** Built with flexible environment configurations and standard deployment structures tailored for platform hosting.

## 📁 Repository Structure

*   `server.py`: The core Flask application handling API routing, error logic, and CORS configurations.
*   `sales_data.csv`: The underlying data source containing `person`, `month`, and `salary` parameters.
*   `sales_model.py`: Predictive script logic for processing variations or forecasting within the dataset.
*   `generate_charts.py`: Standalone script for generating data visualization components.
*   `render.yaml`: Configuration blueprint used to deploy the web service automatically on Render.
*   `requirements.txt` & `runtime.txt`: Deployment dependency and python environment definitions.

## 🛠️ Setup and Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Unais854/AR_Dashboard_Dataset.git](https://github.com/Unais854/AR_Dashboard_Dataset.git)
   cd AR_Dashboard_Dataset

2.Install dependencies:
   pip install -r requirements.txt

💻 Usage
To start the local development server:
   python server.py
By default, the server will bind to port 5000 unless a PORT environment variable is specified.


{
  "John Doe": {
    "total_salary": 50000,
    "monthly": {
      "January": 25000,
      "February": 25000
    }
  }
}
