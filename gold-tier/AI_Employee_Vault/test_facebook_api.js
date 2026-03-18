#!/usr/bin/env node
/**
 * Facebook Direct API Test
 * Tests Facebook connection without MCP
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
console.log('📘 FACEBOOK API - DIRECT TEST');
console.log('============================================================');
console.log('');
console.log('📋 Configuration:');
console.log(`   Page ID: ${facebookPageId}`);
console.log(`   Token: ${facebookAccessToken.substring(0, 30)}...`);
console.log('');

// Test 1: Get Page Info
console.log('🔍 Test 1: Getting Page info...');
const pageUrl = `https://graph.facebook.com/v18.0/${facebookPageId}?fields=name,link&access_token=${facebookAccessToken}`;

try {
  const response = await fetch(pageUrl);
  const data = await response.json();
  
  if (data.error) {
    console.log('❌ API Error:', data.error.message);
    console.log('');
    console.log('⚠️  Your access token is INVALID or EXPIRED!');
    console.log('');
    console.log('📝 To fix:');
    console.log('   1. Go to: https://developers.facebook.com/tools/explorer/');
    console.log('   2. Select your app');
    console.log('   3. Click "Get Token" → "Get Page Access Token"');
    console.log('   4. Select your Page and grant permissions');
    console.log('   5. Copy the NEW token and update .env file');
  } else {
    console.log('✅ SUCCESS! Page found:');
    console.log(`   Name: ${data.name}`);
    console.log(`   Link: ${data.link}`);
    console.log(`   ID: ${data.id}`);
    console.log('');
    console.log('✅ Your Facebook credentials are WORKING!');
  }
} catch (error) {
  console.log('❌ Network Error:', error.message);
}

console.log('');
console.log('============================================================');
