from typing import List, Dict

# YOUR Angular skills from our conversations [cite:4]
CURRENT_SKILLS = ["Angular", "TypeScript", "components", "routing", "services", "forms", "*ngIf", "*ngFor"]
TARGET_SKILLS = ["Angular", "TypeScript", "RxJS", "NgRx", "Testing", "Node.js", "Agile"]

def simple_agent(profile_url: str, dream_role: str) -> Dict:
    gaps = [skill for skill in TARGET_SKILLS if skill not in CURRENT_SKILLS]
    
    roadmap = f"""🚀 30-DAY ROADMAP for {dream_role}

Week 1: RxJS Fundamentals (2hr/day)
• RxJS docs (rxjs.dev)
• Observables, operators, pipes
• Add reactive forms to cart app

Week 2: NgRx State Management
• NgRx.io tutorial  
• Refactor employee dashboard state
• Actions → Reducers → Effects

Week 3: Testing & Performance
• Jasmine/Karma setup
• Unit test your components (80% coverage)
• Lighthouse audit (>90 score)

Week 4: Portfolio + Deploy
• Build portfolio site (your projects)
• Node/Express API basics
• Deploy to Vercel/Netlify"""
    
    return {
        "profile": profile_url,
        "dream_role": dream_role,
        "skills_current": CURRENT_SKILLS,
        "skills_required": TARGET_SKILLS,
        "gaps": gaps[:3],
        "roadmap": roadmap
    }

if __name__ == "__main__":
    print(simple_agent("your-github", "Frontend Developer Angular"))
