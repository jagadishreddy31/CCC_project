# CCC_project
# 📈 Advanced Stock Portfolio Optimizer

A full-stack web application that fetches live stock data and applies advanced optimization algorithms to help users build and analyze high-performance portfolios.

---

## 🚀 Features

* 📊 Live stock data using Yahoo Finance (`yfinance`)
* ⚡ FastAPI backend for high-performance APIs
* 🎨 React.js frontend with a dark-mode stock market UI
* 📉 Interactive charts powered by Recharts
* 🧠 Multiple portfolio optimization algorithms:

  * Greedy (Fractional Knapsack)
  * Dynamic Programming (0/1 Knapsack)
  * Genetic Algorithm (Sharpe Ratio Optimization)
  * Monte Carlo Simulation (Future forecasting)

---

## 🏗️ Tech Stack

### Frontend

* React.js (Vite)
* Recharts (data visualization)
* Vanilla CSS (custom dark theme)
* Lucide React (icons)

### Backend

* FastAPI
* Python
* yfinance (stock data)
* NumPy, Pandas, SciPy (data processing)

---

## 📂 Project Structure

```
Advanced-Stock-Portfolio-Optimizer/
│
├── backend/
│   ├── main.py
│   ├── services.py
│   ├── requirements.txt
│   └── algorithms/
│       ├── greedy.py
│       ├── dp_knapsack.py
│       ├── genetic.py
│       └── monte_carlo.py
│
├── frontend/
│   ├── package.json
│   └── src/
│       ├── App.jsx
│       ├── index.css
│       └── components/
│           ├── Dashboard.jsx
│           ├── Charts.jsx
│           └── RiskMeter.jsx
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/jagadishreddy31/CCC_project.git
cd your-repo
```

---

### 2️⃣ Backend Setup (FastAPI)

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

---

### 3️⃣ Frontend Setup (React + Vite)

```bash
cd frontend
npm install
npm run dev
```

Frontend will run at:

```
http://localhost:5173
```

---

## 📡 API Endpoints

| Endpoint    | Method | Description                 |
| ----------- | ------ | --------------------------- |
| `/prices`   | GET    | Fetch live stock data       |
| `/optimize` | POST   | Run optimization algorithms |
| `/simulate` | POST   | Run Monte Carlo simulation  |

---

## 🧠 Algorithms Explained

### 🔹 Greedy (Fractional Knapsack)

Ranks stocks based on return-to-risk ratio and allocates capital efficiently.

### 🔹 Dynamic Programming (0/1 Knapsack)

Selects the best combination of discrete stock purchases (1 share each) within a fixed budget.

### 🔹 Genetic Algorithm

Evolves portfolio weights to maximize Sharpe Ratio using selection, crossover, and mutation.

### 🔹 Monte Carlo Simulation

Uses Geometric Brownian Motion to simulate thousands of possible future portfolio outcomes.

---

## 🎨 UI Highlights

* Dark mode stock market theme (green/red indicators)
* Smooth animations and gradients
* Interactive charts for:

  * Portfolio allocation
  * Risk distribution
  * Monte Carlo simulations

---

## 🧪 Testing

### Backend

```bash
uvicorn main:app --reload
```

Visit:

```
http://127.0.0.1:8000/docs
```

### Frontend

```bash
npm run dev
```

---

## ⚠️ Notes

* `yfinance` is used as a free data source (not guaranteed for production reliability).
* This project is for educational and analytical purposes only — not financial advice.

---

## 🔮 Future Improvements

* Add real-time WebSocket updates
* User authentication & saved portfolios
* Deployment (Docker + Cloud)
* Advanced risk metrics (VaR, CVaR)
* Support for fractional shares

---

## 🤝 Contributing

Pull requests are welcome. For major changes, open an issue first to discuss your ideas.

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

Your Name
GitHub: https://github.com/jagadishreddy31

---
