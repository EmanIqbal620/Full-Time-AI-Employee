const fs = require("fs");
const path = require("path");
require("dotenv").config({ path: path.join(__dirname, "../../watcher_scripts/.env") });
const nodemailer = require("nodemailer");

const VAULT = process.env.VAULT_PATH || "";
const APPROVED = path.join(VAULT, "Approved");
const DONE = path.join(VAULT, "Done");
const LOG = path.join(VAULT, "Logs", "activity_log.md");

const transporter = nodemailer.createTransport({
    service: "gmail",
    auth: {
        user: process.env.GMAIL_USER,
        pass: process.env.GMAIL_APP_PASSWORD,
    },
});

function log(msg) {
    const entry = `${new Date().toISOString()} | EMAIL_MCP | ${msg}\n`;
    fs.appendFileSync(LOG, entry);
    console.log(entry.trim());
}

function extractField(content, field) {
    const match = content.match(new RegExp(`\\*\\*${field}:\\*\\* (.+)`));
    return match ? match[1].trim() : null;
}

function extractBody(content) {
    const start = content.indexOf("---\n\n") + 5;
    const end = content.lastIndexOf("\n---\n##");
    return start > 5 ? content.substring(start, end > start ? end : content.length).trim() : null;
}

function processApprovedEmails() {
    if (!fs.existsSync(APPROVED)) return;
    
    const files = fs.readdirSync(APPROVED).filter(f => f.startsWith("DRAFT_REPLY") && f.endsWith(".md"));
    
    files.forEach(file => {
        const fullPath = path.join(APPROVED, file);
        const content = fs.readFileSync(fullPath, "utf8");
        const to = extractField(content, "To");
        const subject = extractField(content, "Subject");
        const body = extractBody(content);
        
        if (!to || !subject || !body) {
            log(`SKIPPED | ${file} | Missing fields`);
            return;
        }
        
        transporter.sendMail({ from: process.env.GMAIL_USER, to, subject, text: body }, (err, info) => {
            if (err) {
                log(`FAILED | ${file} | ${err.message}`);
            } else {
                log(`SENT | ${file} | To: ${to}`);
                if (!fs.existsSync(DONE)) fs.mkdirSync(DONE, { recursive: true });
                fs.renameSync(fullPath, path.join(DONE, file));
            }
        });
    });
}

console.log("Email MCP Server started - checking Approved/ every 30 seconds");
setInterval(processApprovedEmails, 30000);
processApprovedEmails();
