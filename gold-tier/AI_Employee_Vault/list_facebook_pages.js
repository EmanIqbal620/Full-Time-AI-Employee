#!/usr/bin/env node
/**
 * List All Pages You Manage
 * Shows all Facebook Pages your token has access to
 */

import { readFileSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

// Load .env file
const envPath = join(__dirname, '.env');
let facebookAccessToken = '';

try {
  const envContent = readFileSync(envPath, 'utf-8');
  for (const line of envContent.split('\n')) {
    if (line.startsWith('FACEBOOK_ACCESS_TOKEN=')) {
      facebookAccessToken = line.split('=')[1].trim();
    }
  }
} catch (error) {
  console.error('Error reading .env file:', error.message);
  process.exit(1);
}

console.log('============================================================');
console.log('📋 PAGES YOU MANAGE');
console.log('============================================================');
console.log('');

// Get list of pages
const pagesUrl = `https://graph.facebook.com/v18.0/me/accounts?access_token=${facebookAccessToken}`;

try {
  const response = await fetch(pagesUrl);
  const data = await response.json();
  
  if (data.error) {
    console.log('❌ Error:', data.error.message);
  } else if (data.data && data.data.length > 0) {
    console.log(`✅ Found ${data.data.length} Page(s):`);
    console.log('');
    
    data.data.forEach((page, index) => {
      console.log(`${index + 1}. ${page.name}`);
      console.log(`   Page ID: ${page.id}`);
      console.log(`   Access Token: ${page.access_token.substring(0, 30)}...`);
      console.log(`   Permissions: ${page.permissions ? page.permissions.join(', ') : 'N/A'}`);
      console.log('');
    });
    
    console.log('============================================================');
    console.log('📝 TO USE A PAGE:');
    console.log('============================================================');
    console.log('');
    console.log('1. Choose a page from the list above');
    console.log('2. Copy its Page ID and access_token');
    console.log('3. Update .env file:');
    console.log('');
    console.log('   FACEBOOK_PAGE_ID=<page_id_from_above>');
    console.log('   FACEBOOK_ACCESS_TOKEN=<access_token_from_above>');
    console.log('');
    console.log('4. Run: python3 watcher_scripts/post_facebook.py');
    console.log('');
  } else {
    console.log('❌ No pages found!');
    console.log('');
    console.log('This means:');
    console.log('   - You dont have any Facebook Pages, OR');
    console.log('   - Your token doesnt have page permissions');
    console.log('');
    console.log('To fix:');
    console.log('   1. Create a Facebook Page: https://www.facebook.com/pages/create/');
    console.log('   2. OR regenerate token with pages_manage_posts permission');
  }
} catch (error) {
  console.log('❌ Network Error:', error.message);
}

console.log('');
console.log('============================================================');
