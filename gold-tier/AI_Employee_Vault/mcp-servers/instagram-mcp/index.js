#!/usr/bin/env node
/**
 * Instagram MCP Server
 *
 * Model Context Protocol server for Instagram Graph API integration.
 * Uses Facebook Graph API (Instagram is owned by Facebook).
 *
 * Environment Variables:
 * - FACEBOOK_PAGE_ID: Facebook Page ID (connected to Instagram)
 * - FACEBOOK_ACCESS_TOKEN: Page Access Token with Instagram permissions
 * - INSTAGRAM_ACCOUNT_ID: Instagram Business Account ID (optional, auto-detected)
 *
 * Setup:
 * 1. Connect Instagram to Facebook Page
 * 2. Add Instagram Graph API to Facebook App
 * 3. Get token with instagram_basic and instagram_content_publish permissions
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
const INSTAGRAM_ACCOUNT_ID = process.env.INSTAGRAM_ACCOUNT_ID || "";

/**
 * Instagram Graph API Client
 */
class InstagramClient {
  constructor(pageId, accessToken, igAccountId) {
    this.pageId = pageId;
    this.accessToken = accessToken;
    this.igAccountId = igAccountId;
    this.baseUrl = "https://graph.facebook.com/v18.0";
  }

  /**
   * Get Instagram Account ID from Facebook Page
   */
  async getInstagramAccount() {
    try {
      const url = `${this.baseUrl}/${this.pageId}?fields=instagram_business_account&access_token=${this.accessToken}`;
      const response = await fetch(url);
      const data = await response.json();
      
      if (data.instagram_business_account) {
        this.igAccountId = data.instagram_business_account.id;
        return { success: true, id: this.igAccountId };
      }
      return { success: false, error: "Instagram account not connected" };
    } catch (error) {
      return { success: false, error: error.message };
    }
  }

  /**
   * Post image to Instagram
   */
  async postImage(imageUrl, caption) {
    try {
      // Step 1: Create media container
      const createUrl = `${this.baseUrl}/${this.pageId}/media`;
      const createParams = new URLSearchParams({
        image_url: imageUrl,
        caption: caption,
        access_token: this.accessToken,
      });

      const createResponse = await fetch(`${createUrl}?${createParams}`, {
        method: 'POST',
      });
      const createData = await createResponse.json();

      if (!createData.id) {
        return { success: false, error: createData.error?.message || "Failed to create media" };
      }

      const creationId = createData.id;

      // Step 2: Publish the media
      const publishUrl = `${this.baseUrl}/${this.pageId}/media_publish`;
      const publishParams = new URLSearchParams({
        creation_id: creationId,
        access_token: this.accessToken,
      });

      const publishResponse = await fetch(`${publishUrl}?${publishParams}`, {
        method: 'POST',
      });
      const publishData = await publishResponse.json();

      if (publishData.id) {
        return {
          success: true,
          post_id: publishData.id,
          url: `https://www.instagram.com/p/${publishData.id}`,
        };
      }

      return { success: false, error: "Failed to publish" };
    } catch (error) {
      return { success: false, error: error.message };
    }
  }

  /**
   * Post carousel (multiple images) to Instagram
   */
  async postCarousel(imageUrls, caption) {
    try {
      const children = JSON.stringify(imageUrls.map(url => ({ image_url: url })));
      
      const createUrl = `${this.baseUrl}/${this.pageId}/media`;
      const createParams = new URLSearchParams({
        caption: caption,
        media_type: "CAROUSEL",
        children: children,
        access_token: this.accessToken,
      });

      const createResponse = await fetch(`${createUrl}?${createParams}`, {
        method: 'POST',
      });
      const createData = await createResponse.json();

      if (!createData.id) {
        return { success: false, error: createData.error?.message };
      }

      // Publish
      const publishUrl = `${this.baseUrl}/${this.pageId}/media_publish`;
      const publishParams = new URLSearchParams({
        creation_id: createData.id,
        access_token: this.accessToken,
      });

      const publishResponse = await fetch(`${publishUrl}?${publishParams}`, {
        method: 'POST',
      });
      const publishData = await publishResponse.json();

      return {
        success: publishData.id ? true : false,
        post_id: publishData.id,
      };
    } catch (error) {
      return { success: false, error: error.message };
    }
  }

  /**
   * Get Instagram media/posts
   */
  async getMedia(limit = 10) {
    try {
      if (!this.igAccountId) {
        await this.getInstagramAccount();
      }

      const url = `${this.baseUrl}/${this.igAccountId}/media?limit=${limit}&fields=id,caption,media_type,media_url,permalink,timestamp&access_token=${this.accessToken}`;
      const response = await fetch(url);
      const data = await response.json();

      return {
        success: true,
        media: data.data || [],
      };
    } catch (error) {
      return { success: false, error: error.message };
    }
  }

  /**
   * Get Instagram insights
   */
  async getInsights(metric = "impressions", days = 7) {
    try {
      if (!this.igAccountId) {
        await this.getInstagramAccount();
      }

      const url = `${this.baseUrl}/${this.igAccountId}/insights`;
      const params = new URLSearchParams({
        metric: metric,
        period: "day",
        access_token: this.accessToken,
      });

      const response = await fetch(`${url}?${params}`);
      const data = await response.json();

      return {
        success: true,
        data: data.data || [],
      };
    } catch (error) {
      return { success: false, error: error.message };
    }
  }
}

// Initialize Instagram client
const instagramClient = new InstagramClient(
  FACEBOOK_PAGE_ID,
  FACEBOOK_ACCESS_TOKEN,
  INSTAGRAM_ACCOUNT_ID
);

/**
 * MCP Server Definition
 */
const server = new Server(
  {
    name: "instagram-mcp",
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
        name: "instagram_post_image",
        description: "Post an image to Instagram",
        inputSchema: {
          type: "object",
          properties: {
            image_url: {
              type: "string",
              description: "URL of the image to post",
            },
            caption: {
              type: "string",
              description: "Caption for the post (max 2200 chars)",
              maxLength: 2200,
            },
          },
          required: ["image_url", "caption"],
        },
      },
      {
        name: "instagram_post_carousel",
        description: "Post multiple images (carousel) to Instagram",
        inputSchema: {
          type: "object",
          properties: {
            image_urls: {
              type: "array",
              description: "Array of image URLs (2-10 images)",
              items: { type: "string" },
              minItems: 2,
              maxItems: 10,
            },
            caption: {
              type: "string",
              description: "Caption for the post",
              maxLength: 2200,
            },
          },
          required: ["image_urls", "caption"],
        },
      },
      {
        name: "instagram_get_media",
        description: "Get recent Instagram posts",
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
        name: "instagram_get_insights",
        description: "Get Instagram account insights/metrics",
        inputSchema: {
          type: "object",
          properties: {
            metric: {
              type: "string",
              description: "Metric to retrieve (impressions, reach, engagement, etc.)",
              default: "impressions",
            },
            days: {
              type: "number",
              description: "Number of days to look back",
              default: 7,
            },
          },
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
          text: "Instagram credentials not configured. Set FACEBOOK_PAGE_ID and FACEBOOK_ACCESS_TOKEN environment variables.\n\n📝 Setup:\n1. Connect Instagram to Facebook Page\n2. Add Instagram Graph API to Facebook App\n3. Get token with instagram_basic and instagram_content_publish permissions\n4. Add to .env file",
        },
      ],
      isError: true,
    };
  }

  try {
    switch (name) {
      case "instagram_post_image":
        return await handleInstagramPostImage(args);

      case "instagram_post_carousel":
        return await handleInstagramPostCarousel(args);

      case "instagram_get_media":
        return await handleInstagramGetMedia(args);

      case "instagram_get_insights":
        return await handleInstagramGetInsights(args);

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

async function handleInstagramPostImage(args) {
  const { image_url, caption } = args;

  // Check if Instagram account is connected
  const igAccount = await instagramClient.getInstagramAccount();
  if (!igAccount.success) {
    return {
      content: [
        {
          type: "text",
          text: `❌ Instagram account not connected to Facebook Page.\n\nSetup:\n1. Go to Facebook Page Settings\n2. Connect Instagram Business account\n3. Try again`,
        },
      ],
      isError: true,
    };
  }

  const result = await instagramClient.postImage(image_url, caption);

  if (result.success) {
    return {
      content: [
        {
          type: "text",
          text: `✅ Instagram post successful!\n\nPost ID: ${result.post_id}\nURL: ${result.url}\n\nCaption: ${caption.substring(0, 100)}...`,
        },
      ],
    };
  } else {
    return {
      content: [
        {
          type: "text",
          text: `❌ Instagram post failed: ${result.error}`,
        },
      ],
      isError: true,
    };
  }
}

async function handleInstagramPostCarousel(args) {
  const { image_urls, caption } = args;

  const igAccount = await instagramClient.getInstagramAccount();
  if (!igAccount.success) {
    return {
      content: [
        {
          type: "text",
          text: `❌ Instagram account not connected`,
        },
      ],
      isError: true,
    };
  }

  const result = await instagramClient.postCarousel(image_urls, caption);

  if (result.success) {
    return {
      content: [
        {
          type: "text",
          text: `✅ Instagram carousel posted!\n\nPost ID: ${result.post_id}\nImages: ${image_urls.length}`,
        },
      ],
    };
  } else {
    return {
      content: [
        {
          type: "text",
          text: `❌ Failed: ${result.error}`,
        },
      ],
      isError: true,
    };
  }
}

async function handleInstagramGetMedia(args) {
  const { limit = 10 } = args;

  const result = await instagramClient.getMedia(limit);

  if (result.success) {
    const mediaSummary = result.media
      .map((m, i) => `${i + 1}. ${m.media_type} - ${m.caption?.substring(0, 30) || "[No caption]"}`)
      .join('\n');

    return {
      content: [
        {
          type: "text",
          text: `📷 Recent Instagram Posts (${result.media.length}):\n\n${mediaSummary}`,
        },
      ],
    };
  } else {
    return {
      content: [
        {
          type: "text",
          text: `❌ Failed: ${result.error}`,
        },
      ],
      isError: true,
    };
  }
}

async function handleInstagramGetInsights(args) {
  const { metric = "impressions", days = 7 } = args;

  const result = await instagramClient.getInsights(metric, days);

  if (result.success) {
    return {
      content: [
        {
          type: "text",
          text: `📊 Instagram Insights - ${metric}\n\n${JSON.stringify(result.data, null, 2)}`,
        },
      ],
    };
  } else {
    return {
      content: [
        {
          type: "text",
          text: `❌ Failed: ${result.error}`,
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
  console.error("Instagram MCP Server running on stdio");
}

main().catch((error) => {
  console.error("Fatal error:", error);
  process.exit(1);
});
