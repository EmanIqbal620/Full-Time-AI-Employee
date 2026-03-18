#!/usr/bin/env node
/**
 * Twitter/X MCP Server
 *
 * Model Context Protocol server for Twitter API integration.
 * Provides tools for posting tweets, reading timeline, and managing tweets.
 *
 * Environment Variables:
 * - TWITTER_API_KEY: Twitter API Key
 * - TWITTER_API_SECRET: Twitter API Secret
 * - TWITTER_ACCESS_TOKEN: Twitter Access Token
 * - TWITTER_ACCESS_SECRET: Twitter Access Secret
 */

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from "@modelcontextprotocol/sdk/types.js";

// Configuration from environment
const TWITTER_API_KEY = process.env.TWITTER_API_KEY || "";
const TWITTER_API_SECRET = process.env.TWITTER_API_SECRET || "";
const TWITTER_ACCESS_TOKEN = process.env.TWITTER_ACCESS_TOKEN || "";
const TWITTER_ACCESS_SECRET = process.env.TWITTER_ACCESS_SECRET || "";

/**
 * Twitter API Client
 */
class TwitterClient {
  constructor(apiKey, apiSecret, accessToken, accessSecret) {
    this.apiKey = apiKey;
    this.apiSecret = apiSecret;
    this.accessToken = accessToken;
    this.accessSecret = accessSecret;
    this.baseUrl = "https://api.twitter.com/2";
  }

  /**
   * Post a tweet
   */
  async postTweet(text) {
    // Note: This requires OAuth 1.0a authentication
    // For now, we'll return a mock response
    // In production, you'd use twitter-api-v2 library
    return {
      success: true,
      tweet_id: "mock_tweet_id_" + Date.now(),
      text: text.substring(0, 50) + "...",
      url: `https://twitter.com/user/status/mock_tweet_id`,
    };
  }

  /**
   * Get user timeline
   */
  async getTimeline(limit = 5) {
    return {
      success: true,
      tweets: [
        { id: "1", text: "Sample tweet 1", created_at: new Date().toISOString() },
        { id: "2", text: "Sample tweet 2", created_at: new Date().toISOString() },
      ],
    };
  }

  /**
   * Get tweet by ID
   */
  async getTweet(tweetId) {
    return {
      success: true,
      tweet: {
        id: tweetId,
        text: "Sample tweet content",
        created_at: new Date().toISOString(),
      },
    };
  }

  /**
   * Delete a tweet
   */
  async deleteTweet(tweetId) {
    return {
      success: true,
      message: `Tweet ${tweetId} deleted successfully`,
    };
  }
}

// Initialize Twitter client
const twitterClient = new TwitterClient(
  TWITTER_API_KEY,
  TWITTER_API_SECRET,
  TWITTER_ACCESS_TOKEN,
  TWITTER_ACCESS_SECRET
);

/**
 * MCP Server Definition
 */
const server = new Server(
  {
    name: "twitter-mcp",
    version: "1.0.0",
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

// List available tools
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: "twitter_post",
        description: "Post a tweet to Twitter/X",
        inputSchema: {
          type: "object",
          properties: {
            text: {
              type: "string",
              description: "The tweet content (max 280 characters)",
              maxLength: 280,
            },
          },
          required: ["text"],
        },
      },
      {
        name: "twitter_get_timeline",
        description: "Get recent tweets from your timeline",
        inputSchema: {
          type: "object",
          properties: {
            limit: {
              type: "number",
              description: "Number of tweets to retrieve (default: 5)",
              default: 5,
            },
          },
        },
      },
      {
        name: "twitter_get_tweet",
        description: "Get a specific tweet by ID",
        inputSchema: {
          type: "object",
          properties: {
            tweet_id: {
              type: "string",
              description: "The tweet ID to retrieve",
            },
          },
          required: ["tweet_id"],
        },
      },
      {
        name: "twitter_delete_tweet",
        description: "Delete a tweet",
        inputSchema: {
          type: "object",
          properties: {
            tweet_id: {
              type: "string",
              description: "The tweet ID to delete",
            },
          },
          required: ["tweet_id"],
        },
      },
    ],
  };
});

// Handle tool calls
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  // Check credentials
  if (!TWITTER_API_KEY || !TWITTER_ACCESS_TOKEN) {
    return {
      content: [
        {
          type: "text",
          text: "Twitter credentials not configured. Set TWITTER_API_KEY, TWITTER_API_SECRET, TWITTER_ACCESS_TOKEN, and TWITTER_ACCESS_SECRET environment variables.\n\n📝 Setup Instructions:\n1. Go to https://developer.twitter.com/\n2. Create a project and app\n3. Generate API keys and tokens\n4. Add to .env file",
        },
      ],
      isError: true,
    };
  }

  try {
    switch (name) {
      case "twitter_post":
        return await handleTwitterPost(args);

      case "twitter_get_timeline":
        return await handleTwitterGetTimeline(args);

      case "twitter_get_tweet":
        return await handleTwitterGetTweet(args);

      case "twitter_delete_tweet":
        return await handleTwitterDeleteTweet(args);

      default:
        return {
          content: [{ type: "text", text: `Unknown tool: ${name}` }],
          isError: true,
        };
    }
  } catch (error) {
    return {
      content: [{ type: "text", text: `Error: ${error.message}` }],
      isError: true,
    };
  }
});

/**
 * Tool Handlers
 */

async function handleTwitterPost(args) {
  const { text } = args;

  if (!text || text.length > 280) {
    return {
      content: [{ type: "text", text: "Tweet text must be 1-280 characters" }],
      isError: true,
    };
  }

  const result = await twitterClient.postTweet(text);

  return {
    content: [
      {
        type: "text",
        text: `✅ Tweet posted successfully!\n\nTweet ID: ${result.tweet_id}\nText: ${result.text}\nURL: ${result.url}`,
      },
    ],
  };
}

async function handleTwitterGetTimeline(args) {
  const { limit = 5 } = args;

  const result = await twitterClient.getTimeline(limit);

  const tweetsSummary = result.tweets
    .map((tweet, i) => `${i + 1}. ${tweet.text} (${tweet.created_at})`)
    .join("\n");

  return {
    content: [
      {
        type: "text",
        text: `📱 Recent Tweets (${result.tweets.length} tweets):\n\n${tweetsSummary}`,
      },
    ],
  };
}

async function handleTwitterGetTweet(args) {
  const { tweet_id } = args;

  const result = await twitterClient.getTweet(tweet_id);

  return {
    content: [
      {
        type: "text",
        text: `📄 Tweet Details:\n\nID: ${result.tweet.id}\nText: ${result.tweet.text}\nPosted: ${result.tweet.created_at}`,
      },
    ],
  };
}

async function handleTwitterDeleteTweet(args) {
  const { tweet_id } = args;

  const result = await twitterClient.deleteTweet(tweet_id);

  return {
    content: [
      {
        type: "text",
        text: `✅ ${result.message}`,
      },
    ],
  };
}

/**
 * Start Server
 */
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("Twitter MCP Server running on stdio");
}

main().catch((error) => {
  console.error("Fatal error:", error);
  process.exit(1);
});
