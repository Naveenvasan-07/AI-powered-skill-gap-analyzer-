import streamlit as st
import matplotlib.pyplot as plt
import re

st.set_page_config(page_title="Hexagon - AI Skills Gap Analyzer", layout="centered")

# -------------------------
# 🎨 Custom UI Styling
# -------------------------

st.markdown("""
<style>
html, body, [class*="css"]  {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}

div[data-testid="stVerticalBlock"] {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(20px);
    border-radius: 20px;
    padding: 30px;
    box-shadow: 0 0 40px rgba(0, 0, 0, 0.4);
}

.stButton>button {
    width: 100%;
    padding: 14px;
    border-radius: 12px;
    background: linear-gradient(45deg, #00c6ff, #0072ff);
    color: white;
    font-size: 16px;
    font-weight: 600;
    border: none;
}

.stButton>button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 20px #00c6ff;
}

.matched {
    background-color: #00c853;
    padding: 6px 12px;
    border-radius: 20px;
    margin: 5px;
    display: inline-block;
}

.missing {
    background-color: #d50000;
    padding: 6px 12px;
    border-radius: 20px;
    margin: 5px;
    display: inline-block;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# 🎯 Title Section
# -------------------------

st.markdown("<h1 style='text-align:center;'>🎯 Hexagon</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>AI-Powered Career Readiness System</p>", unsafe_allow_html=True)

# -------------------------
# 1️⃣ Student Input
# -------------------------

name = st.text_input("Enter your Name")
cgpa = st.slider("Select your CGPA", 0.0, 10.0)

student_skills_input = st.text_area("Enter your Skills (comma or new line separated)")
student_cert_input = st.text_area("Enter your Certifications (comma or new line separated)")

job_role = st.selectbox(
    "Select Job Role",
    ["Data Analyst", "Software Developer", "AI Engineer",
     "Machine Learning Engineer", "Data Scientist",
     "Cloud Engineer", "Cybersecurity Analyst", "DevOps Engineer"]
)

# -------------------------
# 2️⃣ Job Role Skill Database
# -------------------------

job_roles = {
    "Data Analyst": ["python", "sql", "excel", "power bi", "statistics"],
    "Software Developer": ["python", "java", "dsa", "git", "sql"],
    "AI Engineer": ["python", "machine learning", "deep learning", "nlp", "tensorflow"],
    "Machine Learning Engineer": ["python", "machine learning", "deep learning", "sql", "model deployment", "probability", "statistics"],
    "Data Scientist": ["python","r", "machine learning", "statistics & probability", "sql", "data visualization"],
    "Cloud Engineer": ["cloud fundamentals","aws basics","linux basics","networking basics",
                       "virtual machines", "docker basics", "basic scripting",
                       "devops fundamentals","cloud security basics","monitoring tools"],
    "Cybersecurity Analyst": ["cybersecurity basics","network fundamentals","linux basics",
                              "security tools basics","vulnerability scanning",
                              "ethical hacking basics", "incident handling basics",
                              "firewall basics","cryptography basics","risk awareness"],
    "DevOps Engineer": ["linux basics","cloud fundamentals","docker basics",
                        "kubernetes basics","ci/cd basics","scripting basics",
                        "monitoring tools", "devops culture"],
     "Mechanical Design Engineer": ["solidworks", "autocad", "catia", "mechanics", "manufacturing processes"],

    "Automobile Engineer": ["automotive systems", "engine basics", "vehicle dynamics", "cad tools"],

    "Electrical Design Engineer": ["electrical circuits", "power systems", "etap", "transformer basics"],

    "Electronics Engineer": ["analog electronics", "digital electronics", "pcb design", "microcontrollers"],

    "Civil Site Engineer": ["autocad", "construction management", "structural basics", "estimation"],

    "Robotics Engineer": ["robotics basics", "arduino", "raspberry pi", "control systems", "python"],
     "AI Research Engineer": ["python", "machine learning", "deep learning", "research papers", "mathematics"],

    "Data Engineer": ["python", "sql", "data pipelines", "etl", "big data basics"],

    "MLOps Engineer": ["machine learning", "model deployment", "docker", "kubernetes", "cloud ml"],

    "Automation Engineer": ["plc basics", "scada basics", "industrial automation", "control systems"],

    "Renewable Energy Engineer": ["solar systems", "power electronics", "energy management", "electrical basics"],

    "Industrial Engineer": ["operations research", "supply chain basics", "quality control", "lean manufacturing"],
     "Frontend Developer": ["html", "css", "javascript", "react", "git", "ui/ux basics"],

    "Backend Developer": ["python", "java", "nodejs", "sql", "api development", "database design"],

    "Full Stack Developer": ["html", "css", "javascript", "react", "python", "sql", "git"],

    "Mobile App Developer": ["java", "kotlin", "flutter", "android basics", "api integration"],

    "Blockchain Developer": ["blockchain basics", "solidity", "ethereum", "smart contracts", "cryptography"],

    "Game Developer": ["c++", "unity", "game physics", "data structures", "graphics basics"],

    "AR/VR Developer": ["unity", "c#", "3d modeling basics", "vr development", "computer graphics"],

    "Embedded Systems Engineer": ["c programming", "microcontrollers", "arduino", "embedded c", "iot basics"],

    "IoT Engineer": ["arduino", "esp32", "sensor integration", "mqtt", "cloud iot", "embedded c"]
}

# -------------------------
# 3️⃣ Recommendations
# -------------------------

recommendations = {
    "Data Scientist": {
        "advanced_skills": ["tableau", "pandas", "numpy", "scikit-learn"],
        "certifications": ["Google Data Analytics", "IBM Data Science"],
    },
    "Cloud Engineer": {
        "advanced_skills": ["aws solution architect", "terraform", "kubernetes"],
        "certifications": ["AWS Certified Solutions Architect", "Azure Administrator"],
    },
    "AI Engineer": {
        "advanced_skills": ["transformers", "pytorch", "llms"],
        "certifications": ["DeepLearning.AI Certification"],
    },
    "Machine Learning Engineer": {
        "advanced_skills": ["mlops", "docker", "model monitoring"],
        "certifications": ["TensorFlow Developer Certificate"],
    },
    "Cybersecurity Analyst": {
        "advanced_skills": ["penetration testing", "siem tools", "soc operations"],
        "certifications": ["CEH", "CompTIA Security+"],
    },
    "DevOps Engineer": {
        "advanced_skills": ["ansible", "jenkins", "terraform"],
        "certifications": ["Docker Certified Associate"],
    },
    "Software Developer": {
        "advanced_skills": ["system design", "api development", "microservices"],
        "certifications": ["Oracle Java Certification"],
    },
    "Data Analyst": {
        "advanced_skills": ["tableau", "advanced excel", "data cleaning"],
        "certifications": ["Google Data Analytics"],
    },
      "Mechanical Design Engineer": {
        "advanced_skills": ["finite element analysis (ansys)","computational fluid dynamics","gd&t","product lifecycle management","design for manufacturing"],
        "certifications": ["Certified SolidWorks Professional (CSWP)","Autodesk AutoCAD Professional Certification","ANSYS Certification","Six Sigma Green Belt"],
    },
    "Automobile Engineer": {
        "advanced_skills": ["electric vehicle systems","battery management systems","matlab simulink","can protocol","automotive embedded systems"],
        "certifications": ["EV Technology Certification","MATLAB Certification","Automotive SPICE Foundation","SAE Automotive Training"],
    },
    "Electrical Design Engineer": {
        "advanced_skills": ["power system protection","scada systems","plc programming","load flow analysis (etap)","smart grid technology"],
        "certifications": ["ETAP Certification","PLC Certification (Siemens/Allen Bradley)","SCADA Certification","Electrical Safety Certification"],
    },
    "Electronics Engineer": {
        "advanced_skills": ["vlsi design","fpga programming","embedded linux","signal processing","multi-layer pcb design"],
        "certifications": ["VLSI Certification","ARM Embedded Certification","Altium PCB Design Certification","IoT Certification"],
    },
    "Civil Site Engineer": {
        "advanced_skills": ["staad pro","primavera","bim modeling","quantity surveying","structural analysis"],
        "certifications": ["STAAD Pro Certification","Primavera Certification","BIM Certification","Construction Project Management Certification"],
    },
    "Robotics Engineer": {
        "advanced_skills": ["ros","computer vision (opencv)","slam algorithms","autonomous navigation","reinforcement learning"],
        "certifications": ["ROS Certification","NVIDIA Jetson AI Certification","Robotics Specialization","Embedded Systems Certification"],
    }
}
# -------------------------
# 4 Job Application Links
# -------------------------

job_links = {
    "Data Scientist": {
        "LinkedIn": "https://www.linkedin.com/jobs/search/?keywords=Data%20Scientist",
        "Indeed": "https://www.indeed.com/jobs?q=Data+Scientist",
        "Naukri": "https://www.naukri.com/data-scientist-jobs",
        "Foundit": "https://www.foundit.in/srp/results?query=Data%20Scientist",
        "Freshersworld": "https://www.freshersworld.com/jobs/jobsearch/data-scientist-jobs",
    },
    "Cloud Engineer": {
        "LinkedIn": "https://www.linkedin.com/jobs/search/?keywords=Cloud%20Engineer",
        "Indeed": "https://www.indeed.com/jobs?q=Cloud+Engineer",
        "Naukri": "https://www.naukri.com/cloud-engineer-jobs",
        "Foundit": "https://www.foundit.in/srp/results?query=Cloud%20Engineer",
        "Freshersworld": "https://www.freshersworld.com/jobs/jobsearch/cloud-engineer-jobs"
    },
    "AI Engineer": {
        "LinkedIn": "https://www.linkedin.com/jobs/search/?keywords=AI%20Engineer",
        "Indeed": "https://www.indeed.com/jobs?q=AI+Engineer",
        "Naukri": "https://www.naukri.com/ai-engineer-jobs",
        "Foundit": "https://www.foundit.in/srp/results?query=AI%20Engineer",
        "Freshersworld": "https://www.freshersworld.com/jobs/jobsearch/ai-engineer-jobs"
    },
    "Machine Learning Engineer": {
        "LinkedIn": "https://www.linkedin.com/jobs/search/?keywords=Machine%20Learning%20Engineer",
        "Indeed": "https://www.indeed.com/jobs?q=Machine+Learning+Engineer",
        "Naukri": "https://www.naukri.com/machine-learning-engineer-jobs",
        "Foundit": "https://www.foundit.in/srp/results?query=Machine%20Learning%20Engineer",
        "Freshersworld": "https://www.freshersworld.com/jobs/jobsearch/machine-learning-engineer-jobs"
    },
    "Cybersecurity Analyst": {
        "LinkedIn": "https://www.linkedin.com/jobs/search/?keywords=Cybersecurity%20Analyst",
        "Indeed": "https://www.indeed.com/jobs?q=Cybersecurity+Analyst",
        "Naukri": "https://www.naukri.com/cyber-security-analyst-jobs",
        "Foundit": "https://www.foundit.in/srp/results?query=Cybersecurity%20Analyst",
        "Freshersworld": "https://www.freshersworld.com/jobs/jobsearch/cybersecurity-analyst-jobs"
    },
    "DevOps Engineer": {
        "LinkedIn": "https://www.linkedin.com/jobs/search/?keywords=DevOps%20Engineer",
        "Indeed": "https://www.indeed.com/jobs?q=DevOps+Engineer",
        "Naukri": "https://www.naukri.com/devops-engineer-jobs",
        "Foundit": "https://www.foundit.in/srp/results?query=DevOps%20Engineer",
        "Freshersworld": "https://www.freshersworld.com/jobs/jobsearch/devops-engineer-jobs"
    },
    "Software Developer": {
        "LinkedIn": "https://www.linkedin.com/jobs/search/?keywords=Software%20Developer",
        "Indeed": "https://www.indeed.com/jobs?q=Software+Developer",
        "Naukri": "https://www.naukri.com/software-developer-jobs",
         "Foundit": "https://www.foundit.in/srp/results?query=Software%20Developer",
         "Freshersworld": "https://www.freshersworld.com/jobs/jobsearch/software-developer-jobs"
    },
    "Data Analyst": {
        "LinkedIn": "https://www.linkedin.com/jobs/search/?keywords=Data%20Analyst",
        "Indeed": "https://www.indeed.com/jobs?q=Data+Analyst",
        "Naukri": "https://www.naukri.com/data-analyst-jobs",
        "Foundit": "https://www.foundit.in/srp/results?query=Data%20Analyst",
        "Freshersworld": "https://www.freshersworld.com/jobs/jobsearch/data-analyst-jobs"
    },
}
# -------------------------
# 4️⃣ Analyze Button
# -------------------------

if st.button("Analyze My Profile"):

    # Process Skills
    student_skill_list = re.split(r"[,\n]+", student_skills_input)
    student_skill_list = [skill.strip().lower() for skill in student_skill_list if skill.strip() != ""]

    # Process Certifications
    student_cert_list = re.split(r"[,\n]+", student_cert_input)
    student_cert_list = [cert.strip().lower() for cert in student_cert_list if cert.strip() != ""]

    required_skills = [skill.lower() for skill in job_roles[job_role]]
    required_certs = [cert.lower() for cert in recommendations.get(job_role, {}).get("certifications", [])]

    matched_skills = [skill for skill in required_skills if skill in student_skill_list]
    missing_skills = [skill for skill in required_skills if skill not in student_skill_list]

    matched_certs = [cert for cert in required_certs if cert in student_cert_list]
    missing_certs = [cert for cert in required_certs if cert not in student_cert_list]

    # Weighted Score
    skill_score = (len(matched_skills) / len(required_skills)) * 100
    cgpa_score = (cgpa / 10) * 100
    cert_score = (len(matched_certs) / len(required_certs)) * 100 if required_certs else 0

    readiness_score = (0.6 * skill_score) + (0.2 * cgpa_score) + (0.2 * cert_score)

    # -------------------------
    # 📊 Display Results
    # -------------------------

    st.markdown(f"<h2 style='text-align:center;'>Hello {name} 👋</h2>", unsafe_allow_html=True)

    st.markdown(f"""
    <h2 style='text-align:center;'>Career Readiness Score</h2>
    <h1 style='text-align:center; color:#00ffcc;'>{round(readiness_score,2)} %</h1>
    """, unsafe_allow_html=True)

    # Skills
    st.write("### ✅ Matched Skills")
    for skill in matched_skills:
        st.markdown(f"<span class='matched'>{skill}</span>", unsafe_allow_html=True)

    st.write("### ❌ Missing Skills")
    for skill in missing_skills:
        st.markdown(f"<span class='missing'>{skill}</span>", unsafe_allow_html=True)

    # Certifications
    st.write("### 🎓 Matched Certifications")
    for cert in matched_certs:
        st.markdown(f"<span class='matched'>{cert}</span>", unsafe_allow_html=True)

    st.write("### 📌 Missing Certifications")
    for cert in missing_certs:
        st.markdown(f"<span class='missing'>{cert}</span>", unsafe_allow_html=True)

    # Pie Chart
    fig, ax = plt.subplots()
    ax.pie([len(matched_skills), len(missing_skills)],
           labels=["Matched Skills", "Missing Skills"],
           autopct="%1.1f%%")
    st.pyplot(fig)

    # Roadmap
    st.write("### 📚 Personalized Learning Roadmap")
    if missing_skills:
        for skill in missing_skills:
            st.write(f"🔹 Learn {skill} through projects & courses.")
    else:
        st.success("🎉 You are job ready!")

    # Advanced Skills
    st.write("### 🚀 Recommended Advanced Skills")
    for skill in recommendations.get(job_role, {}).get("advanced_skills", []):
        st.write("⭐", skill)

    # Recommended Certifications
    st.write("### 🏆 Recommended Certifications")
    for cert in recommendations.get(job_role, {}).get("certifications", []):
        st.write("🎓", cert)

    # -------------------------
    # Job Application Links
    # -------------------------

    st.write("### 💼 Apply for Jobs")

    links = job_links.get(job_role, {})
    if links:
        for site_name, url in links.items():
            st.markdown(f"[🔗 Apply on {site_name}]({url})")
    else:
        st.info("No job application links available for the selected role.")

    # Final Message (shown once, after everything else)
    if readiness_score >= 70:
        st.success("🔥 Highly Job Ready! Start Applying.")
    else:
        st.warning("📈 Improve missing skills & certifications before applying.")