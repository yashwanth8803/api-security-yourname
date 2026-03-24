# api-security-yourname

Setup
- Copy `.env.example` to `.env` and set `API_KEY` to your OpenWeatherMap API key.
- Install requirements: `pip install -r requirements.txt`
- Run: `python weather.py London`

What are the real-world consequences of exposing an API key on GitHub?
- API keys leaked publicly can be abused to consume service quota, incur costs, or access data and backends using the organization's credentials.

Why does your company's privacy policy prohibit logging city names?
- Logging location can expose personally-identifiable or health-related information; this may violate HIPAA and GDPR data-minimization principles, so we avoid recording or persisting city names.
