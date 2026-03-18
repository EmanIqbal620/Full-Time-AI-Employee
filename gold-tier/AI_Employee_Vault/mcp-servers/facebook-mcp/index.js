#!/usr/bin/env node
/**
 * Facebook MCP Server
 * 
 * Model Context Protocol server for Facebook Graph API integration.
 * Provides tools for posting to Facebook pages, reading insights, and managing posts.
 * 
 * Environment Variables:
 * - FACEBOOK_PAGE_ID: Facebook Page ID
 * - FACEBOOK_ACCESS_TOKEN: Page Access Token with publish_pages permission
 */

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from "@modelcontextprotocol/sdk/types.js";

// Configuration from environment
const FACEBOOK_PAGE_ID = process.env.FACEBOOK_PAGE_ID || "";
const FACEBOOK_ACCESS_TOKEN = process.env.FACEBOOK_ACCESS_TOKEN || "";

/**
 * Facebook Graph API Client
 */
class FacebookClient {
  constructor(pageId, accessToken) {
    this.pageId = pageId;
    this.accessToken = accessToken;
    this.baseUrl = "https://graph.facebook.com/v18.0";
  }

  /**
   * Post to Facebook Page
   */
  async postToPage(message, link = null, photoUrl = null) {
    const url = `${this.baseUrl}/${this.pageId}/feed`;
    
    const params = {
      message: message,
      access_token: this.accessToken,
    };

    if (link) {
      params.link = link;
    }

    if (photoUrl) {
      params.picture = photoUrl;
    }

    try {
      const response = await fetch(url, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: new URLSearchParams(params),
      });

      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.error?.message || `HTTP ${response.status}`);
      }

      const result = await response.json();
      return {
        success: true,
        postId: result.id,
        postUrl: `https://facebook.com/${result.id}`,
      };
    } catch (error) {
      return {
        success: false,
        error: error.message,
      };
    }
  }

  /**
   * Get Page Insights
   */
  async getPageInsights(metric = "page_impressions", days = 7) {
    const url = `${this.baseUrl}/${this.pageId}/insights`;
    const params = {
      metric: metric,
      period: "day",
      since: new Date(Date.now() - days * 24 * 60 * 60 * 1000).toISOString().split('T')[0],
      until: new Date().toISOString().split('T')[0],
      access_token: this.accessToken,
    };

    try {
      const response = await fetch(`${url}?${new URLSearchParams(params)}`);
      
      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.error?.message || `HTTP ${response.status}`);
      }

      const result = await response.json();
      return {
        success: true,
        data: result.data,
      };
    } catch (error) {
      return {
        success: false,
        error: error.message,
      };
    }
  }

  /**
   * Get Page Posts
   */
  async getPagePosts(limit = 10) {
    const url = `${this.baseUrl}/${this.pageId}/posts`;
    const params = {
      limit: limit,
      fields: "id,message,created_time,permalink_url,shares,likes.summary(true),comments.summary(true)",
      access_token: this.accessToken,
    };

    try {
      const response = await fetch(`${url}?${new URLSearchParams(params)}`);
      
      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.error?.message || `HTTP ${response.status}`);
      }

      const result = await response.json();
      return {
        success: true,
        posts: result.data,
        paging: result.paging,
      };
    } catch (error) {
      return {
        success: false,
        error: error.message,
      };
    }
  }

  /**
   * Delete a Post
   */
  async deletePost(postId) {
    const url = `${this.baseUrl}/${postId}`;
    const params = {
      access_token: this.accessToken,
    };

    try {
      const response = await fetch(url, {
        method: 'DELETE',
        body: new URLSearchParams(params),
      });

      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.error?.message || `HTTP ${response.status}`);
      }

      return {
        success: true,
        message: "Post deleted successfully",
      };
    } catch (error) {
      return {
        success: false,
        error: error.message,
      };
    }
  }
}

// Initialize Facebook client
const facebookClient = new FacebookClient(FACEBOOK_PAGE_ID, FACEBOOK_ACCESS_TOKEN);

/**
 * MCP Server Definition
 */
const server = new Server(
  {
    name: "facebook-mcp",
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
        name: "facebook_post",
        description: "Post a message to Facebook Page",
        inputSchema: {
          type: "object",
          properties: {
            message: {
              type: "string",
              description: "The post content/message",
            },
            link: {
              type: "string",
              description: "Optional link to share",
            },
            photo_url: {
              type: "string",
              description: "Optional photo URL to attach",
            },
          },
          required: ["message"],
        },
      },
      {
        name: "facebook_get_posts",
        description: "Get recent posts from Facebook Page",
        inputSchema: {
          type: "object",
          properties: {
            limit: {
              type: "number",
              description: "Number of posts to retrieve (default: 10)",
              default: 10,
            },
          },
        },
      },
      {
        name: "facebook_get_insights",
        description: "Get page insights/metrics",
        inputSchema: {
          type: "object",
          properties: {
            metric: {
              type: "string",
              description: "Metric to retrieve (page_impressions, page_engaged_users, etc.)",
              default: "page_impressions",
            },
            days: {
              type: "number",
              description: "Number of days to look back",
              default: 7,
            },
          },
        },
      },
      {
        name: "facebook_delete_post",
        description: "Delete a Facebook post",
        inputSchema: {
          type: "object",
          properties: {
            post_id: {
              type: "string",
              description: "The post ID to delete",
            },
          },
          required: ["post_id"],
        },
      },
    ],
  };
});

// Handle tool calls
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  // Check credentials
  if (!FACEBOOK_PAGE_ID || !FACEBOOK_ACCESS_TOKEN) {
    return {
      content: [
        {
          type: "text",
          text: "Facebook credentials not configured. Set FACEBOOK_PAGE_ID and FACEBOOK_ACCESS_TOKEN environment variables.",
        },
      ],
      isError: true,
    };
  }

  try {
    switch (name) {
      case "facebook_post":
        return await handleFacebookPost(args);
      
      case "facebook_get_posts":
        return await handleFacebookGetPosts(args);
      
      case "facebook_get_insights":
        return await handleFacebookGetInsights(args);
      
      case "facebook_delete_post":
        return await handleFacebookDeletePost(args);
      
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

async function handleFacebookPost(args) {
  const { message, link, photo_url } = args;

  const result = await facebookClient.postToPage(message, link, photo_url);

  if (result.success) {
    return {
      content: [
        {
          type: "text",
          text: `✅ Facebook post successful!\n\nPost ID: ${result.postId}\nURL: ${result.postUrl}\n\nMessage: ${message.substring(0, 100)}...`,
        },
      ],
    };
  } else {
    return {
      content: [
        {
          type: "text",
          text: `❌ Facebook post failed: ${result.error}`,
        },
      ],
      isError: true,
    };
  }
}

async function handleFacebookGetPosts(args) {
  const { limit = 10 } = args;

  const result = await facebookClient.getPagePosts(limit);

  if (result.success) {
    const postsSummary = result.posts.map((post, i) => 
      `${i + 1}. ${post.message?.substring(0, 50) || "[No text]"}... (${post.created_time})`
    ).join('\n');

    return {
      content: [
        {
          type: "text",
          text: `📱 Recent Facebook Posts (${result.posts.length} posts):\n\n${postsSummary}`,
        },
      ],
    };
  } else {
    return {
      content: [
        {
          type: "text",
          text: `❌ Failed to get posts: ${result.error}`,
        },
      ],
      isError: true,
    };
  }
}

async function handleFacebookGetInsights(args) {
  const { metric = "page_impressions", days = 7 } = args;

  const result = await facebookClient.getPageInsights(metric, days);

  if (result.success) {
    return {
      content: [
        {
          type: "text",
          text: `📊 Facebook Insights - ${metric}\n\n${JSON.stringify(result.data, null, 2)}`,
        },
      ],
    };
  } else {
    return {
      content: [
        {
          type: "text",
          text: `❌ Failed to get insights: ${result.error}`,
        },
      ],
      isError: true,
    };
  }
}

async function handleFacebookDeletePost(args) {
  const { post_id } = args;

  const result = await facebookClient.deletePost(post_id);

  if (result.success) {
    return {
      content: [
        {
          type: "text",
          text: `✅ Post deleted successfully: ${post_id}`,
        },
      ],
    };
  } else {
    return {
      content: [
        {
          type: "text",
          text: `❌ Failed to delete post: ${result.error}`,
        },
      ],
      isError: true,
    };
  }
}

/**
 * Start Server
 */
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("Facebook MCP Server running on stdio");
}

main().catch((error) => {
  console.error("Fatal error:", error);
  process.exit(1);
});
