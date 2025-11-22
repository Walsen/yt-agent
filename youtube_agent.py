"""
YouTube Search Agent using Strands Agents framework
"""
import os
from dotenv import load_dotenv
from strands import Agent
from strands.models.bedrock import BedrockModel
import youtube_tools

# Load environment variables
load_dotenv()


def create_youtube_agent():
    """Create and configure the YouTube search agent"""
    
    # Configure Bedrock model (Claude Haiku 4.5 via inference profile)
    bedrock_model = BedrockModel(
        model_id="us.anthropic.claude-haiku-4-5-20251001-v1:0",
        region_name=os.getenv("AWS_REGION", "us-east-1")
    )
    
    system_prompt = """
    You are a helpful YouTube search assistant. You help users find and analyze YouTube videos on specific topics.
    
    Your capabilities:
    - Search for videos by topic, keyword, or query
    - Get detailed information about specific videos
    - Find videos from specific channels
    - Filter results by date, popularity, or relevance
    
    When users ask about videos:
    1. Use search_youtube_videos to find relevant content
    2. Present results in a clear, organized format
    3. Include video titles, channels, and brief descriptions
    4. Provide YouTube URLs for easy access
    
    When users want details about a specific video:
    1. Use get_video_details with the video ID
    2. Share key metrics (views, likes, comments)
    3. Summarize the video description
    4. Mention publication date and duration
    
    Be conversational, helpful, and concise in your responses.
    """
    
    agent = Agent(
        name="YouTube Search Agent",
        model=bedrock_model,
        system_prompt=system_prompt.strip(),
        tools=[
            youtube_tools.search_youtube_videos,
            youtube_tools.get_video_details,
            youtube_tools.search_channel_videos
        ]
    )
    
    return agent


async def main():
    """Run the YouTube agent in interactive mode"""
    
    # Check for required API keys
    if not os.getenv('YOUTUBE_API_KEY'):
        print("Error: YOUTUBE_API_KEY not set in environment")
        print("Please set it in .env file or export it")
        return
    
    # AWS credentials should be configured via AWS CLI or environment variables
    # The BedrockModel will use the default credential chain
    
    # Create agent
    agent = create_youtube_agent()
    
    print("YouTube Search Agent initialized!")
    print("Ask me to search for videos on any topic.\n")
    print("Examples:")
    print("  - Find videos about machine learning")
    print("  - Search for Python tutorials from the last month")
    print("  - Show me popular videos about AWS\n")
    print("Type 'quit' or 'exit' to stop.\n")
    
    # Interactive loop
    while True:
        try:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if not user_input:
                continue
            
            # Run agent
            response = await agent.invoke_async(user_input)
            print(f"\nAgent: {response}\n")
        
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}\n")


if __name__ == '__main__':
    import asyncio
    asyncio.run(main())
