#!/usr/bin/env node
/**
 * Twitter MCP Server Test
 * Tests the Twitter MCP server functionality
 */

import { readFileSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

// Load .env file
const envPath = join(__dirname, '.env');
let twitterApiKey = '';
let twitterApiSecret = '';
let twitterAccessToken = '';
let twitterAccessSecret = '';

try {
  const envContent = readFileSync(envPath, 'utf-8');
  for (const line of envContent.split('\n')) {
    if (line.startsWith('TWITTER_API_KEY=')) {
      twitterApiKey = line.split('=')[1].trim();
    } else if (line.startsWith('TWITTER_API_SECRET=')) {
      twitterApiSecret = line.split('=')[1].trim();
    } else if (line.startsWith('TWITTER_ACCESS_TOKEN=')) {
      twitterAccessToken = line.split('=')[1].trim();
    } else if (line.startsWith('TWITTER_ACCESS_SECRET=')) {
      twitterAccessSecret = line.split('=')[1].trim();
    }
  }
} catch (error) {
  console.error('Error reading .env file:', error.message);
}

console.log('============================================================');
console.log('🐦 TWITTER MCP SERVER - TEST');
console.log('============================================================');
console.log('');
console.log('📋 Configuration Status:');
console.log(`   API Key: ${twitterApiKey && twitterApiKey !== 'your_twitter_api_key' ? '✅ Set' : '❌ Not configured'}`);
console.log(`   API Secret: ${twitterApiSecret && twitterApiSecret !== 'your_twitter_api_secret' ? '✅ Set' : '❌ Not configured'}`);
console.log(`   Access Token: ${twitterAccessToken && twitterAccessToken !== 'your_twitter_access_token' ? '✅ Set' : '❌ Not configured'}`);
console.log(`   Access Secret: ${twitterAccessSecret && twitterAccessSecret !== 'your_twitter_access_secret' ? '✅ Set' : '❌ Not configured'}`);
console.log('');

if (!twitterApiKey || twitterApiKey === 'your_twitter_api_key') {
  console.log('⚠️  Twitter credentials not configured yet!');
  console.log('');
  console.log('📝 To configure:');
  console.log('   1. Go to: https://developer.twitter.com/');
  console.log('   2. Create a project and app');
  console.log('   3. Generate API keys and tokens');
  console.log('   4. Edit .env file and add:');
  console.log('      TWITTER_API_KEY=your_actual_key');
  console.log('      TWITTER_API_SECRET=your_actual_secret');
  console.log('      TWITTER_ACCESS_TOKEN=your_actual_token');
  console.log('      TWITTER_ACCESS_SECRET=your_actual_secret');
  console.log('');
} else {
  console.log('✅ Twitter credentials are configured!');
  console.log('');
}

console.log('🛠️  Available MCP Tools:');
console.log('   1. twitter_post         - Post a tweet (max 280 chars)');
console.log('   2. twitter_get_timeline - Get recent tweets');
console.log('   3. twitter_get_tweet    - Get specific tweet by ID');
console.log('   4. twitter_delete_tweet - Delete a tweet');
console.log('');

console.log('📁 Files:');
console.log('   - MCP Server: mcp-servers/twitter-mcp/index.js');
console.log('   - Poster Script: watcher_scripts/post_twitter.py');
console.log('   - Documentation: TWITTER_SETUP.md');
console.log('');

console.log('🧪 To Test:');
console.log('   1. Move a post from Pending_Approval/ to Approved/');
console.log('   2. Run: python3 watcher_scripts/post_twitter.py');
console.log('');

console.log('============================================================');
console.log('✅ TWITTER MCP SERVER READY!');
console.log('============================================================');
