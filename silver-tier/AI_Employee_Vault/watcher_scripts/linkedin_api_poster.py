import requests, os, logging
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")
logger = logging.getLogger(__name__)

VAULT = Path("/mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault")
load_dotenv(dotenv_path=str(VAULT/"watcher_scripts/.env"))
TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN","")

def get_urn():
    r = requests.get(
        "https://api.linkedin.com/v2/userinfo",
        headers={"Authorization": f"Bearer {TOKEN}"}
    )
    sub = r.json().get("sub","")
    return f"urn:li:person:{sub}"

def post(content, urn):
    r = requests.post(
        "https://api.linkedin.com/rest/posts",
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "LinkedIn-Version": "202411",
            "X-Restli-Protocol-Version": "2.0.0"
        },
        json={
            "author": urn,
            "commentary": content,
            "visibility": "PUBLIC",
            "distribution": {
                "feedDistribution": "MAIN_FEED",
                "targetEntities": [],
                "thirdPartyDistributionChannels": []
            },
            "lifecycleState": "PUBLISHED",
            "isReshareDisabledByAuthor": False
        }
    )
    if r.status_code in [200,201]:
        logger.info("✅ Posted to LinkedIn!")
        return True
    logger.error(f"Failed: {r.status_code} - {r.text}")
    return False

def get_content(fp):
    text = fp.read_text()
    start = text.find("# LinkedIn Post Draft\n")
    if start != -1:
        start += len("# LinkedIn Post Draft\n")
        end = text.find("\n---\nMove to Approved")
        return text[start:end if end!=-1 else len(text)].strip()
    return text.strip()

def run():
    if not TOKEN:
        logger.error("LINKEDIN_ACCESS_TOKEN not in .env!")
        return
    approved = VAULT/"Approved"
    done     = VAULT/"Done"
    done.mkdir(exist_ok=True)
    posts = list(approved.glob("LINKEDIN_POST_*.md")) if approved.exists() else []
    if not posts:
        logger.info("No approved posts found!")
        return
    urn = get_urn()
    logger.info(f"Posting as: {urn}")
    for pf in posts:
        content = get_content(pf)
        logger.info(f"Posting: {pf.name}")
        ok = post(content, urn)
        pf.rename(done/pf.name)
        with open(VAULT/"Logs/activity_log.md","a") as f:
            f.write(f"{datetime.now().isoformat()} | POSTED | {pf.name} | LinkedIn | {'Success' if ok else 'Failed'}\n")

if __name__=="__main__":
    run()
