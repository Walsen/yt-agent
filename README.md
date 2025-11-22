# YouTube Search Agent with Strands Agents

An AI agent powered by Strands Agents framework that searches and analyzes YouTube videos on specific topics.

## Features

- Search YouTube videos by topic/keyword with filters
- Get detailed video information (views, likes, duration, tags)
- Search videos from specific channels
- Natural language conversational interface
- Powered by Claude 3.5 Sonnet

## Setup

1. Install dependencies with uv

```bash
uv sync
```

2. Configure credentials

   - YouTube API key from [Google Cloud Console](https://console.cloud.google.com/)
   - AWS credentials configured via `aws configure` or environment variables
   - Ensure you have access to Claude 3.5 Haiku in AWS Bedrock

3. Create `.env` file

```bash
cp .env.example .env
# Edit .env and add your API keys
```

1. Run the agent:
```bash
uv run youtube_agent.py
```

## Usage Examples

The agent can handle queries like:
- "Find videos about machine learning"
- "Search for Python tutorials from the last month"
- "Show me popular videos about AWS"
- "Get details about video ID dQw4w9WgXcQ"
- "Find recent videos from the channel 'Fireship'"

## Tools Available

- `search_youtube_videos`: Search by query with filters (date, order, max results)
- `get_video_details`: Get detailed info about a specific video
- `search_channel_videos`: Find videos from a specific channel

## Architecture

Built with [Strands Agents](https://strandsagents.com/), a Python framework for creating AI agents with tool integration.

## Author

Developed by **Sergio Rodríguez Inclán**

- Email: sergio.rodriguez@cbba.cloud.org.bo
- Website: https://walsen.website

## License

MIT License - see [LICENSE](LICENSE) file for details.
