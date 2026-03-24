# AI-Powered E-Commerce Dashboard

An interactive analytics dashboard built with Python, Streamlit, Pandas, and Claude API (Anthropic).

## Features

- **Real-time KPI Metrics**: Revenue, orders, average order value, and unique customers
- **Interactive Filters**: Filter by date range, category, region, and order status
- **Visual Analytics**: Monthly revenue trends, category breakdown, top products, and regional performance
- **AI-Powered Insights**: One-click business analysis powered by Claude (Anthropic)

## Tech Stack

- Python
- Streamlit
- Pandas & NumPy
- Anthropic Claude API

## Setup

1. Clone the repository:
```bash
   git clone https://github.com/yourusername/ecommerce-dashboard.git
   cd ecommerce-dashboard
```

2. Install dependencies:
```bash
   pip install -r requirements.txt
```

3. Generate the sample dataset:
```bash
   python generate_data.py
```

4. Add your Anthropic API key:
```bash
   mkdir -p .streamlit
   echo 'ANTHROPIC_API_KEY = "your-key-here"' > .streamlit/secrets.toml
```

5. Run the dashboard:
```bash
   streamlit run app.py
```

## Screenshot

![Dashboard Screenshot](screenshot.png)