# AI Data Analyst Agent

An intelligent autonomous agent for automated data analysis powered by AI.

## Features

- 🤖 **AI-Powered Planning** - LLM-based task planning and execution
- 📊 **Automated EDA** - Exploratory Data Analysis without manual steps
- 🧹 **Data Cleaning** - Handle missing values, duplicates, outliers
- 📈 **Statistical Analysis** - Correlation, distribution, group analysis
- 📉 **Visualization** - Auto-generated charts and heatmaps
- 💾 **Memory & Logging** - Session tracking and audit trails
- 🎨 **Web UI** - Streamlit frontend for easy interaction

## Project Structure

```
ai_data_analyst_agent/
├── app/              # Main application logic
├── agents/           # Planning & validation agents
├── tools/            # Data analysis tools
├── memory/           # Session store & logging
├── ui/               # Streamlit frontend
├── datasets/         # Input data files
├── outputs/          # Generated charts & reports
├── tests/            # Unit tests
├── requirements.txt  # Dependencies
└── README.md         # This file
```

## Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env with your API keys
```

4. Run the API:
```bash
uvicorn app.api:app --reload
```

## Usage

### Web UI
```bash
streamlit run ui/streamlit_app.py
```

### Command Line
```python
from app.main import run_agent

result = run_agent("datasets/sample.csv")
```

## Dependencies

- pandas - Data manipulation
- numpy - Numerical computing
- matplotlib - Visualization
- seaborn - Statistical visualization
- scikit-learn - Machine learning
- openai - LLM API
- streamlit - Web UI framework
- python-dotenv - Environment management

## Configuration

Set the following environment variables in `.env`:

```
OPENAI_API_KEY=your_api_key
MODEL_NAME=gpt-4o-mini
MAX_ITERATIONS=10
DEBUG=False
SECRET_KEY=your_secret_key
ACCESS_TOKEN_EXPIRE_MINUTES=60
MAX_UPLOAD_MB=10
```

## Development

Run tests:
```bash
python -m pytest tests/
```

## License

MIT License

## Contributing

Contributions welcome! Please submit PRs with tests.
