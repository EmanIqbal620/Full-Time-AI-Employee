#!/usr/bin/env node
/**
 * Facebook Token Debug Script
 * Helps identify what's wrong with your token
 */

import { readFileSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

// Load .env file
const envPath = join(__dirname, '.env');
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
  process.exit(1);
}

console.log('============================================================');
console.log('🔍 FACEBOOK TOKEN DEBUGGER');
console.log('============================================================');
console.log('');
console.log('📋 Your Configuration:');
console.log(`   Page ID: ${facebookPageId}`);
console.log(`   Token starts with: ${facebookAccessToken.substring(0, 20)}...`);
console.log(`   Token length: ${facebookAccessToken.length} characters`);
console.log('');

// Check token format
if (!facebookAccessToken.startsWith('EAA')) {
  console.log('❌ TOKEN FORMAT ERROR: Token should start with "EAA"');
  console.log('   Your token starts with:', facebookAccessToken.substring(0, 5));
} else {
  console.log('✅ Token format looks correct (starts with EAA)');
}
console.log('');

// Test 1: Debug Token via Facebook API
console.log('🔍 Test 1: Debugging token with Facebook...');
const debugUrl = `https://graph.facebook.com/debug_token?input_token=${facebookAccessToken}&access_token=${facebookAccessToken}`;

try {
  const response = await fetch(debugUrl);
  const data = await response.json();
  
  console.log('Facebook Response:');
  console.log(JSON.stringify(data, null, 2));
  console.log('');
  
  if (data.data && data.data.is_valid) {
    console.log('✅ Token is VALID!');
    console.log(`   User ID: ${data.data.user_id}`);
    console.log(`   App ID: ${data.data.app_id}`);
    console.log(`   Expires: ${new Date(data.data.expires_at * 1000).toLocaleString()}`);
  } else {
    console.log('❌ Token is INVALID');
    if (data.error) {
      console.log(`   Error: ${data.error.message}`);
    }
  }
} catch (error) {
  console.log('❌ Network Error:', error.message);
}

console.log('');
console.log('============================================================');
console.log('📝 NEXT STEPS:');
console.log('============================================================');
console.log('');
console.log('If token is INVALID, do this:');
console.log('');
console.log('1. Go to: https://developers.facebook.com/tools/explorer/');
console.log('2. Select your app at the top');
console.log('3. Click "Get Token" button (NOT Generate Access Token)');
console.log('4. Click "Get Page Access Token" (this opens a popup)');
console.log('5. In the popup, SELECT YOUR PAGE');
console.log('6. Click "Continue"');
console.log('7. The token in the input box is your NEW Page Access Token');
console.log('8. Copy the ENTIRE token (it\'s long!)');
console.log('9. Update .env file with the new token');
console.log('');
console.log('⚠️  Common mistakes:');
console.log('   - Copying user token instead of Page token');
console.log('   - Token has spaces or line breaks');
console.log('   - Token expired (they expire in ~1 hour)');
console.log('   - Wrong app selected');
console.log('');
console.log('============================================================');
