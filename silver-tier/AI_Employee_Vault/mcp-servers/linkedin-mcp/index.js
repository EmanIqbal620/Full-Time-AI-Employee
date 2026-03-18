#!/usr/bin/env node
/**
 * LinkedIn MCP Server
 * Allows Qwen/Claude to create and post LinkedIn content
 */

const { Server } = require("@modelcontextprotocol/sdk/server/index.js");
const { StdioServerTransport } = require("@modelcontextprotocol/sdk/server/stdio.js");
const {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} = require("@modelcontextprotocol/sdk/types.js");
const fs = require("fs");
const path = require("path");
const { spawn } = require("child_process");
require("dotenv").config({ path: path.join(__dirname, "../../watcher_scripts/.env") });

const VAULT_PATH = process.env.VAULT_PATH || "";
const LINKEDIN_EMAIL = process.env.LINKEDIN_EMAIL || "";
const LINKEDIN_PASSWORD = process.env.LINKEDIN_PASSWORD || "";

const server = new Server(
  {
    name: "linkedin-mcp",
    version: "0.1.0",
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
        name: "create_linkedin_post",
        description: "Create a LinkedIn post draft and save to Pending_Approval/",
        inputSchema: {
          type: "object",
          properties: {
            topic: {
              type: "string",
              description: "The topic or theme for the post",
            },
            content: {
              type: "string",
              description: "The post content (optional, will generate if not provided)",
            },
            hashtags: {
              type: "array",
              items: { type: "string" },
              description: "List of hashtags (3-5 recommended)",
            },
          },
          required: ["topic"],
        },
      },
      {
        name: "post_linkedin",
        description: "Post approved LinkedIn content using Playwright automation",
        inputSchema: {
          type: "object",
          properties: {
            filename: {
              type: "string",
              description: "Name of the approved post file in Approved/ folder",
            },
          },
          required: ["filename"],
        },
      },
      {
        name: "list_linkedin_drafts",
        description: "List all pending LinkedIn post drafts",
        inputSchema: {
          type: "object",
          properties: {},
        },
      },
    ],
  };
});

// Handle tool calls
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  if (name === "create_linkedin_post") {
    return await createLinkedInPost(args);
  } else if (name === "post_linkedin") {
    return await postToLinkedIn(args);
  } else if (name === "list_linkedin_drafts") {
    return await listLinkedInDrafts();
  } else {
    return {
      content: [{ type: "text", text: `Unknown tool: ${name}` }],
      isError: true,
    };
  }
});

async function createLinkedInPost({ topic, content, hashtags }) {
  const timestamp = new Date().toISOString();
  const dateStr = timestamp.split("T")[0];
  const filename = `LINKEDIN_POST_${topic.replace(/\s+/g, "_").substring(0, 20)}_${dateStr.replace(/-/g, "")}.md`;
  
  const postContent = content || generatePostContent(topic, hashtags);
  
  const filePath = path.join(VAULT_PATH, "Pending_Approval", filename);
  const fileContent = `---
type: linkedin_post
topic: ${topic}
created: ${timestamp}
status: pending_approval
platform: linkedin
---

# LinkedIn Post Draft

${postContent}

---
## How To Approve
Move this file to Approved/ folder - post will be published automatically

## How To Reject
Move this file to Rejected/ folder
`;

  fs.writeFileSync(filePath, fileContent);

  return {
    content: [
      {
        type: "text",
        text: `✅ LinkedIn post draft created: ${filename}\n\nLocation: Pending_Approval/${filename}\n\nTo publish: Move file to Approved/ folder`,
      },
    ],
  };
}

async function postToLinkedIn({ filename }) {
  const approvedPath = path.join(VAULT_PATH, "Approved", filename);

  if (!fs.existsSync(approvedPath)) {
    return {
      content: [{ type: "text", text: `❌ File not found: ${approvedPath}` }],
      isError: true,
    };
  }

  // Call the LinkedIn API poster (not browser automation)
  const posterScript = path.join(VAULT_PATH, "../watcher_scripts/linkedin_api_poster.py");
  
  return new Promise((resolve) => {
    const pythonProcess = spawn("python3", [posterScript], {
      stdio: ['pipe', 'pipe', 'pipe'],
      env: { 
        ...process.env,
        LINKEDIN_ACCESS_TOKEN: LINKEDIN_ACCESS_TOKEN,
        LINKEDIN_PERSON_URN: LINKEDIN_PERSON_URN,
        VAULT_PATH: VAULT_PATH
      }
    });

    let output = "";
    let errorOutput = "";

    pythonProcess.stdout.on('data', (data) => {
      output += data.toString();
      console.error(`stdout: ${data}`);
    });

    pythonProcess.stderr.on('data', (data) => {
      errorOutput += data.toString();
      console.error(`stderr: ${data}`);
    });

    pythonProcess.on('close', (code) => {
      if (code === 0) {
        resolve({
          content: [{ 
            type: "text", 
            text: `✅ LinkedIn post published successfully!\n\nFile: ${filename}\nCheck activity log for details.`,
          }],
        });
      } else {
        resolve({
          content: [{ 
            type: "text", 
            text: `⚠️ LinkedIn post completed with code ${code}\n\nFile: ${filename}\nOutput: ${output}\nErrors: ${errorOutput}`,
          }],
          isError: code !== 0,
        });
      }
    });

    // Return immediately while process runs in background
    setTimeout(() => {
      resolve({
        content: [{ 
          type: "text", 
          text: `🚀 LinkedIn post started in background...\n\nFile: ${filename}\nCheck /tmp/linkedin_post_log.txt for progress`,
        }],
      });
    }, 2000);
  });
}

async function listLinkedInDrafts() {
  const pendingPath = path.join(VAULT_PATH, "Pending_Approval");
  
  if (!fs.existsSync(pendingPath)) {
    return {
      content: [{ type: "text", text: "No Pending_Approval folder found" }],
    };
  }

  const files = fs.readdirSync(pendingPath)
    .filter(f => f.startsWith("LINKEDIN_POST_") && f.endsWith(".md"));

  if (files.length === 0) {
    return {
      content: [{ type: "text", text: "No LinkedIn drafts found" }],
    };
  }

  const list = files.map(f => `- ${f}`).join("\n");

  return {
    content: [
      {
        type: "text",
        text: `📋 LinkedIn Drafts (${files.length}):\n\n${list}`,
      },
    ],
  };
}

function generatePostContent(topic, hashtags = []) {
  const defaultHashtags = [
    "#Professional",
    "#Career",
    "#Networking",
    "#Growth",
    "#Learning",
  ];

  const tags = hashtags.length > 0 ? hashtags : defaultHashtags;

  return `🌟 ${topic}

I'm excited to share some thoughts on this topic.

[Your content here - add your personal experience, insights, or announcement]

Key takeaways:
• Point 1
• Point 2
• Point 3

What are your thoughts? Let's discuss in the comments!

${tags.join(" ")}`;
}

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("LinkedIn MCP Server running on stdio");
  console.error(`Vault: ${VAULT_PATH}`);
  console.error(`LinkedIn Email: ${LINKEDIN_EMAIL || "NOT SET"}`);
}

main().catch((error) => {
  console.error("Fatal error:", error);
  process.exit(1);
});
