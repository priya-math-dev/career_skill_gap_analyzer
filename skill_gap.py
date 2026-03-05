#Career Skill Gao Analyzer
#Required Skills for each Role
job_roles={
    "Data Analyst":["Python","SQL","Excel","Statistics"," Power BI"],
    "Python developer":["Python","OOP","Git","Django","APL"],
    "Data Scientist":["Python","Machine Learning","Statistics","Pandas","Numpy"]
    }
#User skill input
user_skills=input("Enter your skill(comma separated): ").split(",")

#Clean spaces
user_skills=[skill.strip() for skill in user_skills]

#Choose Role
print("Job_Roles:",list(job_roles.keys()))
role=input("Enter target job role:")

#Compare skill
required=job_roles.get(role,[])

missing=[]
for skill in required:
    if skill  not in user_skills:
        missing.append(skill)

#output
print("Target Role:",role)
print("your skills:",user_skills)
print("Missing Skills:",missing)

#Suggestion
print("Learning Suggestions:")
for m in missing:
    print("-","learn",m)