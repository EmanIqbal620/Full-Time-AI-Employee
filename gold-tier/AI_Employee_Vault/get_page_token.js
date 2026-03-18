#!/usr/bin/env node
/**
 * Get Page Access Token from User Token
 * Exchanges your user token for a page-specific token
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
console.log('🔄 EXCHANGING USER TOKEN FOR PAGE TOKEN');
console.log('============================================================');
console.log('');
console.log(`   Page ID: ${facebookPageId}`);
console.log(`   Using token from: ${facebookAccessToken.substring(0, 20)}...`);
console.log('');

// Step 1: Get Page Token
console.log('📥 Fetching Page Access Token...');
const pageTokenUrl = `https://graph.facebook.com/v18.0/${facebookPageId}?fields=access_token&access_token=${facebookAccessToken}`;

try {
  const response = await fetch(pageTokenUrl);
  const data = await response.json();
  
  if (data.error) {
    console.log('❌ Error:', data.error.message);
  } else if (data.access_token) {
    console.log('✅ SUCCESS! Got Page Access Token!');
    console.log('');
    console.log('📋 NEW Page Access Token:');
    console.log('============================================================');
    console.log(data.access_token);
    console.log('============================================================');
    console.log('');
    console.log('📝 To save it:');
    console.log('   1. Copy the token above (entire string)');
    console.log('   2. Run: nano .env');
    console.log('   3. Replace FACEBOOK_ACCESS_TOKEN with the new token');
    console.log('   4. Save and exit (Ctrl+X, Y, Enter)');
    console.log('');
    
    // Test the new page token
    console.log('🧪 Testing new Page Token...');
    const testUrl = `https://graph.facebook.com/v18.0/${facebookPageId}?fields=name,link&access_token=${data.access_token}`;
    const testResponse = await fetch(testUrl);
    const testData = await testResponse.json();
    
    if (testData.name) {
      console.log('✅ Page Token is WORKING!');
      console.log(`   Page Name: ${testData.name}`);
      console.log(`   Page Link: ${testData.link}`);
    } else {
      console.log('⚠️  Page token test failed:', testData);
    }
  } else {
    console.log('❌ No access_token in response');
    console.log('Response:', JSON.stringify(data, null, 2));
  }
} catch (error) {
  console.log('❌ Network Error:', error.message);
}

console.log('');
console.log('============================================================');
