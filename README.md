# Claude API Smart Routing Cost Optimization

This example demonstrates a 3-layer smart routing system for Claude API requests. It classifies incoming prompts based on complexity and urgency, then selects the most cost-effective Claude model (Haiku, Sonnet, or Opus) for the task. The system aims to optimize API costs by matching request needs with model capabilities, simulating the decision-making process without making actual API calls.

## Language

`python`

## How to Run

1. Save the code as `main.py`.
2. (Optional) Set the `ANTHROPIC_API_KEY` environment variable: `export ANTHROPIC_API_KEY="your_api_key_here"`
3. Run from your terminal: `python main.py`

## Original Article

This example accompanies the Turkish article: [Claude API Maliyetlerini Yarıya İndirmek: 3 Katmanlı Akıllı Yönlendirme Sistemi Nasıl Kurulur?](https://fatihsoysal.com/blog/claude-api-maliyetlerini-yariya-indirmek-3-katmanli-akilli-yonlendirme-sistemi-nasil-kurulur/).

## License

MIT — see [LICENSE](LICENSE).
