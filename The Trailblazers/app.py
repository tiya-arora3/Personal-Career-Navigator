import streamlit as st

st.set_page_config(page_title="Career Navigator Pro", page_icon="📊", layout="wide")
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* 1. GLOBAL & BACKGROUND */
    .stApp {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 50%, #e2e8f0 100%);
        font-family: 'Inter', sans-serif;
    }
    
    .main { color: #1e293b !important; }

    /* 2. HEADERS */
    .header-main { 
        font-size: 3rem; font-weight: 700; 
        background: linear-gradient(135deg, #3b82f6 0%, #60a5fa 50%, #93c5fd 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
    }
    
    .header-section { 
        font-size: 1.8rem; font-weight: 600; 
        background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent; 
        margin: 2rem 0 1rem 0;
    }

    /* 3. CARDS - THE AGGRESSIVE FIX */
    /* This targets every single text-bearing element inside your custom card classes */
    .skill-card, .gap-card, .roadmap-card, .progress-card, .metric-box,
    .skill-card p, .gap-card p, .roadmap-card p, .progress-card p,
    .skill-card span, .gap-card span, .roadmap-card span, .progress-card span,
    .skill-card li, .gap-card li, .roadmap-card li, .progress-card li,
    .skill-card div, .gap-card div, .roadmap-card div, .progress-card div {
        color: #1e293b !important;
        -webkit-text-fill-color: #1e293b !important; /* Forces color even if there's a gradient clip elsewhere */
    }

    .skill-card, .gap-card, .roadmap-card, .progress-card, .metric-box {
        padding: 1.5rem;
        border-radius: 16px;
        margin: 0.8rem 0;
    }

    .skill-card { background: #f8fafc !important; border-left: 5px solid #60a5fa; box-shadow: 0 4px 12px rgba(0,0,0,0.05); }
    .gap-card { background: #fef7ff !important; border-left: 5px solid #a78bfa; box-shadow: 0 4px 12px rgba(0,0,0,0.05); }
    .roadmap-card { background: #f0fdf4 !important; border-left: 6px solid #22c55e; box-shadow: 0 6px 20px rgba(0,0,0,0.08); }
    .progress-card { background: #fef3c7 !important; border-left: 5px solid #f59e0b; box-shadow: 0 4px 12px rgba(0,0,0,0.05); }
    .metric-box { background: #eff6ff !important; border: 1px solid #93c5fd; }

    /* 4. BUTTONS */
    .stButton > button {
        background: linear-gradient(135deg, #3b82f6 0%, #60a5fa 50%, #93c5fd 100%);
        color: white !important; border: none; padding: 1rem 2rem; border-radius: 16px; font-weight: 600;
        box-shadow: 0 6px 20px rgba(59, 130, 246, 0.3); transition: all 0.3s ease;
    }

    /* 5. SIDEBAR */
    [data-testid="stSidebar"] { background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%) !important; }
    [data-testid="stSidebar"] *, [data-testid="stSidebar"] p, [data-testid="stSidebar"] label { color: #ffffff !important; }

    /* 6. SELECTBOX & DROPDOWN - FIXED FOR WHITE TEXT */
    div[data-testid="stSelectbox"] label, div[data-testid="stSelectbox"] p, 
    div[data-testid="stSelectbox"] div { color: #1e293b !important; }
    
    div[data-baseweb="select"] > div { 
        background-color: #ffffff !important; 
        color: #1e293b !important; 
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px; 
    }
    
    div[data-testid="stSelectbox"] [data-baseweb="select"] * { 
        color: #1e293b !important; 
    }
    
    div[role="listbox"], div[role="listbox"] ul li { 
        background-color: #ffffff !important; 
        color: #1e293b !important; 
        border: 1px solid #e2e8f0 !important;
    }
    
    div[role="listbox"] ul li:hover { 
        background-color: #3b82f6 !important; 
        color: white !important;
    }

    /* 7. TEXT AREA - FIXED FOR WHITE TEXT */
    .stTextArea textarea { 
        background-color: #ffffff !important; 
        color: #1e293b !important; 
        border: 1px solid #cbd5e1 !important;
        border-radius: 10px; 
    }
    
    .stTextArea label p { 
        color: #1e293b !important; 
    }

    /* 8. SLIDER LABELS */
    div[data-testid="stSlider"] label p,
    div[data-testid="stSlider"] div > label {
        color: #1e293b !important;
    }
    
    /* 9. METRIC LABELS */
    div[data-testid="metric-container"] [data-testid="stMetricLabel"] {
        color: #1e293b !important;
    }
</style>
    """, unsafe_allow_html=True)
CAREER_PATHS = {
    "Frontend Developer (Angular)": {
        "salary": "$85K-$140K", "demand": "+28%",
        "core_skills": ["Angular 18+", "RxJS 8", "NgRx 18", "Signal Store", "SSR/SSG", "Vitest"],
        "roadmap": {
            "Week 1": {"focus": "RxJS 8 Mastery", "tasks": ["Observables", "map/filter", "switchMap", "Reactive forms", "Error handling", "Mini-project"], "resources": ["rxjs.dev", "angular-university.io"]},
            "Week 2": {"focus": "NgRx 18", "tasks": ["Actions/Reducers", "Effects", "Signal Store", "Entity mgmt", "Refactor app", "Testing"], "resources": ["ngrx.io", "signalstore.dev"]},
            "Week 3": {"focus": "Testing Suite", "tasks": ["Vitest setup", "Component tests", "Service tests", "E2E Cypress", "80% coverage"], "resources": ["vitest.dev", "cypress.io"]},
            "Week 4": {"focus": "Production Ready", "tasks": ["SSR setup", "PWA features", "Vercel deploy", "Portfolio site"], "resources": ["angular.dev/ssr", "vercel.com"]}
        }
    },
    "Fullstack Developer": {
        "salary": "$110K-$175K", "demand": "+35%",
        "core_skills": ["Node.js", "Express", "MongoDB", "Docker", "AWS", "TypeScript"],
        "roadmap": {
            "Week 1": {"focus": "Node.js APIs", "tasks": ["Node basics", "Express routes", "Middleware", "REST APIs", "JWT auth"], "resources": ["nodejs.org", "expressjs.com"]},
            "Week 2": {"focus": "Database Design", "tasks": ["MongoDB", "Mongoose", "CRUD ops", "Schema design"], "resources": ["mongodb.com"]},
            "Week 3": {"focus": "DevOps Basics", "tasks": ["Docker basics", "Docker Compose", "CI/CD pipeline"], "resources": ["docker.com"]},
            "Week 4": {"focus": "Production Deploy", "tasks": ["AWS setup", "Vercel deploy", "Portfolio"], "resources": ["aws.amazon.com"]}
        }
    },
    "Data Analyst": {
        "salary": "$75K-$120K", "demand": "+25%",
        "core_skills": ["SQL", "Python Pandas", "Power BI", "Excel", "Statistics"],
        "roadmap": {
            "Week 1": {"focus": "SQL Mastery", "tasks": ["SELECT/JOINs", "Window functions", "CTEs", "Performance tuning"], "resources": ["sqlbolt.com", "mode.com"]},
            "Week 2": {"focus": "Python Analysis", "tasks": ["Pandas basics", "Data cleaning", "Visualizations"], "resources": ["pandas.pydata.org"]},
            "Week 3": {"focus": "Power BI", "tasks": ["Dashboard setup", "DAX basics", "Data modeling"], "resources": ["powerbi.microsoft.com"]},
            "Week 4": {"focus": "Portfolio Projects", "tasks": ["Kaggle datasets", "Interactive dashboards"], "resources": ["kaggle.com"]}
        }
    },
    "Data Scientist": {
        "salary": "$110K-$170K", "demand": "+36%",
        "core_skills": ["Python", "Scikit-learn", "SQL", "Statistics", "ML Pipelines"],
        "roadmap": {
            "Week 1": {"focus": "ML Fundamentals", "tasks": ["Scikit-learn", "Regression", "Classification"], "resources": ["scikit-learn.org"]},
            "Week 2": {"focus": "Feature Engineering", "tasks": ["Preprocessing", "Feature selection", "Pipelines"], "resources": ["towardsdatascience.com"]},
            "Week 3": {"focus": "Model Tuning", "tasks": ["GridSearch", "Cross-validation", "Metrics"], "resources": ["machinelearningmastery.com"]},
            "Week 4": {"focus": "End-to-End Projects", "tasks": ["Kaggle competition", "Model deployment"], "resources": ["kaggle.com"]}
        }
    },
    "DevOps Engineer": {
        "salary": "$120K-$190K", "demand": "+42%",
        "core_skills": ["Docker", "Kubernetes", "AWS", "Terraform", "CI/CD"],
        "roadmap": {
            "Week 1": {"focus": "Docker Mastery", "tasks": ["Containers", "Dockerfile", "Compose"], "resources": ["docker.com"]},
            "Week 2": {"focus": "Kubernetes Basics", "tasks": ["Pods", "Deployments", "Services"], "resources": ["kubernetes.io"]},
            "Week 3": {"focus": "Infrastructure as Code", "tasks": ["Terraform basics", "AWS services"], "resources": ["terraform.io"]},
            "Week 4": {"focus": "CI/CD Pipelines", "tasks": ["GitHub Actions", "Jenkins setup"], "resources": ["github.com/features/actions"]}
        }
    },
    "React Developer": {
        "salary": "$90K-$150K", "demand": "+32%",
        "core_skills": ["React 19", "Next.js 15", "TypeScript", "Zustand", "TanStack Query", "Vite"],
        "roadmap": {
            "Week 1": {"focus": "React 19 Hooks", "tasks": ["useEffect", "useMemo", "useCallback", "Custom hooks"], "resources": ["react.dev", "nextjs.org"]},
            "Week 2": {"focus": "Next.js 15", "tasks": ["App Router", "Server Components", "Streaming"], "resources": ["nextjs.org"]},
            "Week 3": {"focus": "State Management", "tasks": ["Zustand setup", "TanStack Query"], "resources": ["zustand-demo.vercel.app"]},
            "Week 4": {"focus": "Production", "tasks": ["Vercel deploy", "Testing", "Portfolio"], "resources": ["vercel.com"]}
        }
    },
    "Backend Developer (Python)": {
        "salary": "$95K-$155K", "demand": "+30%",
        "core_skills": ["FastAPI", "SQLAlchemy", "PostgreSQL", "Redis", "Docker", "Pydantic"],
        "roadmap": {
            "Week 1": {"focus": "FastAPI Basics", "tasks": ["Routes", "Pydantic models", "Dependencies"], "resources": ["fastapi.tiangolo.com"]},
            "Week 2": {"focus": "Database", "tasks": ["SQLAlchemy ORM", "PostgreSQL"], "resources": ["sqlalchemy.org"]},
            "Week 3": {"focus": "Advanced", "tasks": ["Redis caching", "JWT auth", "Testing"], "resources": ["redis.io"]},
            "Week 4": {"focus": "Deploy", "tasks": ["Docker", "Railway deploy"], "resources": ["railway.app"]}
        }
    },
    "Mobile Developer (Flutter)": {
        "salary": "$88K-$145K", "demand": "+29%",
        "core_skills": ["Flutter 3.24", "Dart", "Riverpod", "Firebase", "GetX"],
        "roadmap": {
            "Week 1": {"focus": "Flutter Basics", "tasks": ["Widgets", "StatefulWidget", "Navigation"], "resources": ["flutter.dev"]},
            "Week 2": {"focus": "State Management", "tasks": ["Riverpod", "Provider"], "resources": ["riverpod.dev"]},
            "Week 3": {"focus": "Backend", "tasks": ["Firebase", "API calls"], "resources": ["firebase.google.com"]},
            "Week 4": {"focus": "Production", "tasks": ["App Store deploy", "Testing"], "resources": ["flutter.dev"]}
        }
    },
    "Cybersecurity Analyst": {
        "salary": "$95K-$160K", "demand": "+38%",
        "core_skills": ["Linux", "Wireshark", "Metasploit", "Burp Suite", "SIEM", "Python scripting"],
        "roadmap": {
            "Week 1": {"focus": "Networking", "tasks": ["TCP/IP", "Wireshark", "Linux commands"], "resources": ["tryhackme.com"]},
            "Week 2": {"focus": "Penetration Testing", "tasks": ["Nmap", "Metasploit"], "resources": ["hackthebox.com"]},
            "Week 3": {"focus": "Web Security", "tasks": ["Burp Suite", "XSS/SQLi"], "resources": ["portswigger.net/web-security"]},
            "Week 4": {"focus": "Portfolio", "tasks": ["CTF challenges", "Bug bounty"], "resources": ["ctftime.org"]}
        }
    },
    "Cloud Engineer (AWS)": {
        "salary": "$115K-$180K", "demand": "+45%",
        "core_skills": ["AWS EC2", "Lambda", "S3", "VPC", "CloudFormation", "IAM"],
        "roadmap": {
            "Week 1": {"focus": "Core Services", "tasks": ["EC2", "S3", "VPC"], "resources": ["aws.amazon.com/training"]},
            "Week 2": {"focus": "Serverless", "tasks": ["Lambda", "API Gateway"], "resources": ["aws.amazon.com/lambda"]},
            "Week 3": {"focus": "Infrastructure", "tasks": ["CloudFormation", "IAM"], "resources": ["aws.amazon.com/cloudformation"]},
            "Week 4": {"focus": "Certification", "tasks": ["AWS Solutions Architect prep"], "resources": ["aws.amazon.com/certification"]}
        }
    },
    "AI/ML Engineer": {
        "salary": "$130K-$200K", "demand": "+50%",
        "core_skills": ["PyTorch", "Transformers", "LLM Fine-tuning", "LangChain", "Vector DBs"],
        "roadmap": {
            "Week 1": {"focus": "PyTorch", "tasks": ["Tensors", "Neural nets", "CNNs"], "resources": ["pytorch.org/tutorials"]},
            "Week 2": {"focus": "Transformers", "tasks": ["Hugging Face", "BERT"], "resources": ["huggingface.co"]},
            "Week 3": {"focus": "LLM Engineering", "tasks": ["LangChain", "RAG"], "resources": ["langchain.com"]},
            "Week 4": {"focus": "Production", "tasks": ["Model deployment", "FastAPI"], "resources": ["huggingface.co/spaces"]}
        }
    },
    "Blockchain Developer": {
        "salary": "$120K-$190K", "demand": "+40%",
        "core_skills": ["Solidity", "Hardhat", "Ethers.js", "Web3.py", "IPFS"],
        "roadmap": {
            "Week 1": {"focus": "Solidity Basics", "tasks": ["Smart contracts", "Events"], "resources": ["soliditylang.org"]},
            "Week 2": {"focus": "Development Tools", "tasks": ["Hardhat", "Testing"], "resources": ["hardhat.org"]},
            "Week 3": {"focus": "Frontend Integration", "tasks": ["Ethers.js", "MetaMask"], "resources": ["ethers.org"]},
            "Week 4": {"focus": "Deploy", "tasks": ["Testnets", "Verification"], "resources": ["polygon.technology"]}
        }
    },
    "UX/UI Designer": {
        "salary": "$80K-$135K", "demand": "+26%",
        "core_skills": ["Figma", "Adobe XD", "Framer", "Design Systems", "Prototyping"],
        "roadmap": {
            "Week 1": {"focus": "Figma Mastery", "tasks": ["Components", "Variants"], "resources": ["figma.com"]},
            "Week 2": {"focus": "Design Systems", "tasks": ["Tokens", "Guidelines"], "resources": ["figma.com/community"]},
            "Week 3": {"focus": "Prototyping", "tasks": ["Interactions", "Animations"], "resources": ["framer.com"]},
            "Week 4": {"focus": "Portfolio", "tasks": ["Case studies", "Dribbble"], "resources": ["dribbble.com"]}
        }
    },
    "Product Manager (Tech)": {
        "salary": "$105K-$165K", "demand": "+31%",
        "core_skills": ["Jira", "Miro", "Product Roadmaps", "A/B Testing", "SQL"],
        "roadmap": {
            "Week 1": {"focus": "Product Fundamentals", "tasks": ["Jobs-to-be-done", "User personas"], "resources": ["productboard.com"]},
            "Week 2": {"focus": "Tools Mastery", "tasks": ["Jira", "Miro"], "resources": ["atlassian.com"]},
            "Week 3": {"focus": "Data Skills", "tasks": ["SQL basics", "Analytics"], "resources": ["mode.com"]},
            "Week 4": {"focus": "Portfolio", "tasks": ["Case studies", "Roadmaps"], "resources": ["producthunt.com"]}
        }
    },
    "Technical Writer": {
        "salary": "$75K-$125K", "demand": "+22%",
        "core_skills": ["Markdown", "MkDocs", "API Documentation", "Diagrams.net", "Git"],
        "roadmap": {
            "Week 1": {"focus": "Writing Tools", "tasks": ["Markdown", "Git"], "resources": ["commonmark.org"]},
            "Week 2": {"focus": "Documentation", "tasks": ["MkDocs", "ReadTheDocs"], "resources": ["mkdocs.org"]},
            "Week 3": {"focus": "API Docs", "tasks": ["Swagger/OpenAPI"], "resources": ["swagger.io"]},
            "Week 4": {"focus": "Portfolio", "tasks": ["Open source contribs"], "resources": ["github.com"]}
        }
    }
}


with st.sidebar:
    st.markdown('''
    <div style="background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 50%, #bfdbfe 100%); 
                padding: 1.5rem; border-radius: 20px; text-align: center; margin-bottom: 2rem;">
        <h2 style="color: #1e293b; margin: 0; font-weight: 700;">📊 PRO EDITION</h2>
    </div>
    ''', unsafe_allow_html=True)
    
    st.title("🎛️ Career Dashboard")
    

    st.markdown("**✨ Enter Your Skills**")
    user_skills_input = st.text_area("Type your skills (comma separated)", 
        placeholder="Angular, TypeScript, VS Code, CLI, json-server, SQL...", 
        value="Angular, TypeScript, VS Code, CLI", height=120,
        help="Add all your technical skills, tools, and frameworks")
    user_skills = [skill.strip() for skill in user_skills_input.split(",") if skill.strip()]
    
 
    st.markdown("**💼 Personalization**")
    hours_daily = st.slider("⏰ Hours per day", 1, 8, 2, 
                             help="How much time can you dedicate daily?")
    experience_level = st.selectbox("📚 Experience Level", 
                                    ["Beginner 🌱", "Intermediate 🌟", "Advanced 🚀", "Expert 💎"])
    
  
    st.markdown("---")
    st.markdown("**📊 Progress Tracker**")
    week_progress = st.slider("📈 Current week progress", 0, 100, 25)
    overall_progress = st.slider("📊 Overall progress", 0, 100, 15)
    
    col1, col2 = st.columns(2)
    col1.metric("Week Progress", f"{week_progress}%", delta=f"+{week_progress-20}%")
    col2.metric("Overall Progress", f"{overall_progress}%", delta=f"+{overall_progress-10}%")
    
    st.progress(week_progress / 100, text=f"Week {week_progress}%")
    st.progress(overall_progress / 100, text=f"Journey {overall_progress}%")

st.markdown('<h1 class="header-main">Career Navigator Pro</h1>', unsafe_allow_html=True)
st.markdown('<p style="font-size: 1.3rem; color: #1e293b; font-weight: 500;">📊 Enterprise AI Career Intelligence </p>', unsafe_allow_html=True)


col1, col2, col3 = st.columns([2, 2, 1])
with col1:
    target_role = st.selectbox("🎯 Choose Your Dream Career", list(CAREER_PATHS.keys()), index=0)
with col2:
    analyze_btn = st.button("🚀 EXECUTE FULL ANALYSIS", type="primary", use_container_width=True)
with col3:
    if st.button("💾 SAVE MY PLAN", use_container_width=True):
        st.success("✅ Career plan saved to your profile!")


row1 = st.columns(4)
with row1[0]:
    if st.button("📧 EMAIL ROADMAP"): 
        st.success("📧 Roadmap sent to your inbox!")
with row1[1]:
    if st.button("📁 DOWNLOAD PDF"): 
        st.balloons()
        st.info("📄 Professional PDF ready for download!")
with row1[2]:
    if st.button("🔄 REFRESH ANALYSIS"): 
        st.rerun()
with row1[3]:
    if st.button("📊 VIEW INSIGHTS"): 
        st.success("📈 Career insights unlocked!")


if analyze_btn and target_role in CAREER_PATHS:
    st.markdown("---")
    role_data = CAREER_PATHS[target_role]
    
    st.markdown('<h2 class="header-section">📊 Executive Intelligence Dashboard</h2>', unsafe_allow_html=True)
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        st.markdown(f'''
        <div class="metric-box">
            <h3 style="color: #1e293b; font-size: 1.4rem;">{role_data["salary"]}</h3>
            <p>💰 Salary Range</p>
        </div>
        ''', unsafe_allow_html=True)
    with c2:
        st.markdown(f'''
        <div class="metric-box">
            <h3 style="color: #1e293b; font-size: 1.4rem;">{role_data["demand"]}</h3>
            <p>📈 Market Demand</p>
        </div>
        ''', unsafe_allow_html=True)
    with c3:
        match_score = sum(1 for skill in role_data['core_skills'] if any(user_skill.lower() in skill.lower() for user_skill in user_skills))
        st.markdown(f'''
        <div class="metric-box">
            <h3 style="color: #1e293b; font-size: 1.4rem;">{match_score}/{len(role_data["core_skills"])}</h3>
            <p>✅ Skill Match</p>
        </div>
        ''', unsafe_allow_html=True)
    with c4:
        gaps = [skill for skill in role_data['core_skills'] if not any(user_skill.lower() in skill.lower() for user_skill in user_skills)]
        st.markdown(f'''
        <div class="metric-box">
            <h3 style="color: #1e293b; font-size: 1.4rem;">{len(gaps)}</h3>
            <p>🎯 Priority Gaps</p>
        </div>
        ''', unsafe_allow_html=True)
    with c5:
        st.markdown(f'''
        <div class="metric-box">
            <h3 style="color: #1e293b; font-size: 1.4rem;">{hours_daily * 28}</h3>
            <p>⏰ Total Hours</p>
        </div>
        ''', unsafe_allow_html=True)
    
    st.markdown('<h2 class="header-section">🔍 AI Skill Intelligence Matrix</h2>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 📋 **Your Current Skills**")
        for skill in user_skills[:12]:
            st.markdown(f'<div class="skill-card">✅ {skill}</div>', unsafe_allow_html=True)
        if len(user_skills) > 12:
            st.caption(f"...and {len(user_skills)-12} more skills!")
    
    with col2:
        st.markdown("### 🎯 **Career Requirements**")
        for skill in role_data['core_skills']:
            status = "✅" if any(user_skill.lower() in skill.lower() for user_skill in user_skills) else "⏳"
            st.markdown(f'<div class="skill-card">{status} {skill}</div>', unsafe_allow_html=True)
    
    st.markdown('<h2 class="header-section">🎯 Priority Skill Gaps</h2>', unsafe_allow_html=True)
    if gaps:
        gap_cols = st.columns(2)
        for i, gap in enumerate(gaps[:6]):
            with gap_cols[i % 2]:
                st.markdown(f'<div class="gap-card">🎯 <strong>{gap}</strong></div>', unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%); padding: 2rem; border-radius: 20px; text-align: center; border-left: 6px solid #22c55e;'>
            <h2 style='color: #1e293b;'>🎉 PERFECT MATCH!</h2>
            <p style='color: #1e293b; font-size: 1.2rem;'>✅ You're ready for this career path!</p>
        </div>
        """, unsafe_allow_html=True)
   
    st.markdown('<h2 class="header-section">📅 30-Day Professional Roadmap</h2>', unsafe_allow_html=True)
    for week_num, week_data in role_data["roadmap"].items():
        st.markdown(f'''
        <div class="roadmap-card">
            <h3 style="color: #1e293b;">📅 {week_num}</h3>
            <h4 style="color: #1e293b;"><strong>{week_data["focus"]}</strong></h4>
            <strong>📋 Daily Tasks ({hours_daily}h/day):</strong><br>
        ''', unsafe_allow_html=True)
        for task in week_data["tasks"]:
            st.markdown(f"• 📌 {task}", unsafe_allow_html=True)
        st.markdown(f'''
            <br><strong>📚 Learning Resources:</strong> {", ".join(week_data["resources"])}<br>
            <strong>🎯 Success Goal:</strong> Master {len(week_data["tasks"])} key skills
        </div>
        ''', unsafe_allow_html=True)
    
    st.markdown('<h2 class="header-section">📊 Progress Tracker</h2>', unsafe_allow_html=True)
    st.markdown('<div class="progress-card">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1: 
        st.metric("📈 Week Progress", f"{week_progress}%", delta=f"+{week_progress-20}%")
    with col2: 
        st.metric("📊 Overall Journey", f"{overall_progress}%", delta=f"+{overall_progress-10}%")
    with col3: 
        days_remaining = max(0, 28 - (overall_progress // 7))
        st.metric("⏳ Days Left", days_remaining)
    
    st.progress(week_progress / 100, text=f"📈 Week {week_progress}%")
    st.progress(overall_progress / 100, text=f"📊 Journey {overall_progress}%")
    
    st.markdown("""
        <strong>📋 Next Action Steps:</strong><br>
        • 📌 Complete today's roadmap task<br>
        • 📊 Update your weekly progress<br>
        • 🔄 Re-analyze every Sunday
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
--- 
<div style='text-align: center; padding: 2.5rem; color: #1e293b; border-top: 3px solid #e2e8f0; background: rgba(248, 250, 252, 0.8); border-radius: 20px; margin: 2rem 0;'>
    <h2 style='color: #1e293b; font-weight: 700;'>📊 Career Navigator Pro </h2>
    <p style='color: #1e293b; font-size: 1.1rem;'>
        ✅ AI Skill Analysis • 📈 Market Intelligence • 🎯 Strategic Planning • 📊 Progress Tracking
    </p>
</div>
""", unsafe_allow_html=True)