import asyncio
import aiohttp
import sys
sys.path.append('core/agents')
from base_agent import Agent

class BugBountyAgent(Agent):
    def __init__(self, target):
        super().__init__(f"bug_hunter_{target}")
        self.target = target
        self.findings = []
    
    async def run(self):
        await self.broadcast(f"Scanning {self.target}", "start")
        
        # Find subdomains
        subs = await self.find_subdomains()
        print(f"[{self.id}] Found {len(subs)} subdomains")
        
        if subs:
            await self.send("arbitrage_001", {"subdomains": subs}, "share_data")
        
        # Check vulns
        for sub in subs[:5]:
            vulns = await self.check_vuln(sub)
            if vulns:
                self.findings.extend(vulns)
                await self.broadcast({"vuln": vulns}, "alert")
        
        return self.findings
    
    async def find_subdomains(self):
        try:
            url = f"https://crt.sh/?q=%.{self.target}&output=json"
            async with aiohttp.ClientSession() as s:
                async with s.get(url, timeout=20) as r:
                    if r.status == 200:
                        data = await r.json()
                        return list(set([e.get("name_value","").lower().strip() 
                                       for e in data if "*" not in e.get("name_value","")]))[:10]
        except:
            pass
        return []
    
    async def check_vuln(self, url):
        try:
            async with aiohttp.ClientSession() as s:
                async with s.get(f"https://{url}", timeout=10, ssl=False) as r:
                    missing = []
                    if "X-Frame-Options" not in r.headers:
                        missing.append("X-Frame-Options")
                    if missing:
                        return [{"url": url, "missing": missing}]
        except:
            pass
        return []
