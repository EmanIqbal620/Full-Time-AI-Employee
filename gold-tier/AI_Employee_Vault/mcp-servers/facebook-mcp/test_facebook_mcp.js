#!/usr/bin/env node
/**
 * Facebook MCP Server Test
 * Tests the Facebook MCP server with your credentials
 */

import { spawn } from 'child_process';
import { readFileSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

// Load .env file
const envPath = join(__dirname, '..', '..', '.env');
let facebookPageId = '';
let facebookAccessToken = '';

try {
  const envContent = readFileSync(envPath, 'utf-8');
  for (const line of envContent.split('\n')) {
    if (line.startsWith('FACEBOOK_PAGE_ID=')) {
      facebookPageId = line.split('=')[1].trim();
    } else if (line.startsWith('FACEBOOK_ACCESS_TOKEN=')) {
      facebookAccessToken = line.split('=')[1].trim();
    }
  }
} catch (error) {
  console.error('Error reading .env file:', error.message);
}

console.log('============================================================');
console.log('📘 FACEBOOK MCP SERVER - TEST');
console.log('============================================================');
console.log('');
console.log('📋 Configuration:');
console.log(`   Page ID: ${facebookPageId || 'NOT SET'}`);
console.log(`   Token: ${facebookAccessToken ? facebookAccessToken.substring(0, 20) + '...' : 'NOT SET'}`);
console.log('');

if (!facebookPageId || !facebookAccessToken) {
  console.error('❌ Facebook credentials not configured!');
  console.error('   Add FACEBOOK_PAGE_ID and FACEBOOK_ACCESS_TOKEN to .env file');
  process.exit(1);
}

// Start MCP server
const mcp = spawn('node', ['index.js'], {
  stdio: ['pipe', 'pipe', 'pipe'],
  env: {
    ...process.env,
    FACEBOOK_PAGE_ID: facebookPageId,
    FACEBOOK_ACCESS_TOKEN: facebookAccessToken
  }
});

let output = '';
let errorOutput = '';

mcp.stdout.on('data', (data) => {
  output += data.toString();
});

mcp.stderr.on('data', (data) => {
  errorOutput += data.toString();
  console.error('MCP STDERR:', data.toString());
});

mcp.on('error', (err) => {
  console.error('Failed to start MCP server:', err.message);
});

// Test 1: List tools
console.log('🛠️  Test 1: Listing MCP tools...');
mcp.stdin.write(JSON.stringify({
  jsonrpc: '2.0',
  id: 1,
  method: 'tools/list',
  params: {}
}) + '\n');

setTimeout(() => {
  if (output.includes('facebook_post')) {
    console.log('✅ MCP Server is working!');
    console.log('');
    console.log('Available tools:');
    
    try {
      const response = JSON.parse(output.trim().split('\n').pop());
      if (response.result && response.result.tools) {
        response.result.tools.forEach(tool => {
          console.log(`   - ${tool.name}: ${tool.description}`);
        });
      }
    } catch (e) {
      console.log('   (parse error, but server is running)');
    }
  } else {
    console.log('⚠️  MCP Server response unclear');
  }
  
  console.log('');
  console.log('============================================================');
  console.log('✅ Test Complete!');
  console.log('============================================================');
  
  mcp.kill();
}, 3000);
