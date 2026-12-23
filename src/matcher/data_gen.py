import random 
import json

def gene_all():
    random.seed(42)
    rng= random

    cities = ["Karachi","Lahore","Multan","Quetta","Islamabaad"]

    skills = [
        "Python", "python", "python ", "Java", "JavaScript", "javascript ", "JS", "TypeScript", "C++", "C#",
        "PHP", "HTML", "html", "CSS", "css", "React", "ReactJS", "Angular", "Vue.js", "Vue3",
        "Node.js", "NodeJS", "Express", "Django", "Flask", "FastAPI", "fastapi", "REST API", "GraphQL", "SQL",
        "sql", " SQL", "MySQL", "PostgreSQL", "Postgres", "MongoDB", "Redis", "scikit-learn", "sklearn", "TensorFlow",
        "PyTorch", "Keras", "Pandas", "NumPy", "Matplotlib", "Machine Learning", "Deep Learning", "NLP", "Computer Vision", "LangChain",
        "Data Analysis", "Power BI", "Tableau", "Excel", "Git", "git", "GitHub", "Docker", "docker ", "Kubernetes",
        "K8s", "AWS", "aws", "Azure", "Google Cloud", "Linux", "CI/CD", "Jenkins", "Figma", "Agile",
    ]

    exp= [0,1,2,3,4,5,6,7,8,9]

    

    def make_candidate(number):
        
        c_id = f"I{number:03}"
        city = rng.choice(cities)
        years_exp = rng.choice(exp)
        if years_exp == 0 :
            skill = rng.sample(skills ,2)
            resume_text = f"I am from {city} and I am a fresh graduate and have relevant skills {','.join(skill)}"
        
        else:
            skill = rng.sample(skills ,3)
            resume_text = f"I am from {city} and have {years_exp} years of experience and have relevant skills {','.join(skill)}"
            

        return{
            'candidate_id': c_id,
            "city": city,
            "raw_skills": skill,
            "years_exp": years_exp,
            "resume_text": resume_text
            }

    def all_candidates():

        candidates = []
        for n in range(1,301):
            candidates.append(make_candidate(n))

        return candidates


    result = all_candidates()


    job_title = [
        "AI Engineer", "Machine Learning Engineer", "Data Scientist", "Agentic AI Developer", "Data Analyst", "Python Developer",
        "Backend Developer", "Frontend Developer", "Full Stack Developer", "React Developer", "Node.js Developer", "Java Developer",
        "JavaScript Developer", "Web Developer", "Software Engineer", "DevOps Engineer", "Cloud Engineer", "AWS Engineer",
        "Database Administrator", "SQL Developer", "Data Engineer", "BI Analyst", "Business Analyst", "Systems Analyst",
        "QA Engineer", "Test Automation Engineer", "Mobile App Developer", "Android Developer", "iOS Developer", "Flutter Developer",
        "UI Designer", "UX Designer", "Product Designer", "Graphic Designer", "WordPress Developer", "PHP Developer",
        "NLP Engineer", "Computer Vision Engineer", "Deep Learning Engineer", "MLOps Engineer", "AI Research Assistant", "Prompt Engineer",
        "Cyber Security Analyst", "Network Engineer", "System Administrator", "IT Support Engineer", "Site Reliability Engineer", "Platform Engineer",
        "Solutions Architect", "Technical Writer", "Product Manager", "Project Manager", "Scrum Master", "Game Developer",
        "Embedded Systems Engineer", "Django Developer", "FastAPI Developer", "API Developer", "Junior Software Engineer", "Data Entry Analyst",
    ]

    def make_job(number):
        
        j_id = f"J{number:0}"
        job_t = rng.choice(job_title)
        r_skill = rng.sample(skills , 3)
        p_skill = rng.sample(skills, 2)
        t = rng.randint(1,31)
        cre = f"2026-07-{t:02}"


        return{
            "job_id" : j_id , 
            "title" : job_t,
            "required_skills" : r_skill,
            "preferred_skills" : p_skill,
            "created_at" : cre
            }

    def all_jobs():

        jobs = []
        for n in range(1,61):
            jobs.append(make_job(n))

        return jobs

    wo = all_jobs()

    def make_application(number):
        _id = rng.choice(result)
        ch_id = _id["candidate_id"]
        k = rng.choice(wo)
        k_id = k["job_id"]
        mo = rng.randint(7,11)
        d = rng.randint(1,31)
        mod_ = f"2026-{mo:02}-{d:02}"
        sd = rng.randint(0,1)

        return{
            "candidate_id" : ch_id ,
            "job_id" : k_id,
            "applied_at" : mod_ ,
            "shortlisted" : sd  
        }

    def all_app():

        app = []
        for n in range(1,1201):
            app.append(make_application(n))

        return app

    a = all_app()

    return result , wo , a 


def save_file(records , path):
    with open(path, "w") as f:
        for item in records :
            f.write(json.dumps(item) + "\n")

if __name__ == "__main__":
    can , jo , ap = gene_all()
    save_file(can,"data/synthetic/candidates.jsonl")
    save_file(jo,"data/synthetic/jobs.jsonl")
    save_file(ap,"data/synthetic/applications.jsonl")