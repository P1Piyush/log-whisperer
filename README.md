# 🔮 LogWhisperer

An AI-powered CLI tool designed for DevOps and SREs. It parses massive server and application log files, extracts critical errors, and uses AI (like Gemini or OpenAI) to summarize the root cause and suggest actionable fixes.

## ✨ Features
- **Fast Parsing:** Quickly scans gigabytes of logs to find `ERROR`, `FATAL`, and `Exception` traces.
- **AI Analysis:** Sends the compressed error traces to an LLM for intelligent root-cause analysis.
- **Actionable Insights:** Instead of reading through thousands of lines, get a 3-bullet point summary of what broke and how to fix it.
- **Beautiful UI:** Built with `rich` for a gorgeous terminal experience.

## 📦 Installation

```bash
git clone https://github.com/P1Piyush/log-whisperer.git
cd log-whisperer
pip install -r requirements.txt
pip install -e .
```

## 🚀 Usage

Run the tool against any log file:
```bash
log-whisperer /var/log/nginx/error.log
```

*(Note: Requires setting the `AI_API_KEY` environment variable for real AI integration).*

## 🤝 Contributing
Pull requests are welcome! We're looking to add support for structured JSON logs and AWS CloudWatch integration.

## 📄 License
MIT License
