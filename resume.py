# ============================================================
#                PROFESSIONAL RESUME GENERATOR
# ============================================================

print("=" * 70)
print("PROFESSIONAL RESUME GENERATOR".center(70))
print("=" * 70)

# ============================================================
# 1. CONTACT INFORMATION
# ============================================================

full_name = input("\nEnter Full Name                     : ")
email = input("Enter Email ID                      : ")
mobile = input("Enter Mobile Number                 : ")
linkedin = input("Enter LinkedIn URL                  : ")
github = input("Enter GitHub URL                    : ")
portfolio = input("Enter Portfolio URL                 : ")

# ============================================================
# 2. PROFESSIONAL SUMMARY
# ============================================================

summary = input("\nEnter Professional Summary          : ")

# ============================================================
# 3. TECHNICAL SKILLS
# ============================================================

programming_languages = input("\nProgramming Languages               : ")
data_science = input("Data Science Skills                 : ")
machine_learning = input("Machine Learning Skills             : ")
deep_learning = input("Deep Learning Skills                : ")
database = input("Database Skills                     : ")
tools = input("Tools & Technologies                : ")
soft_skills = input("Soft Skills                         : ")

# ============================================================
# 4. EDUCATION
# ============================================================

program = input("\nProgram (B.Tech/M.Tech/etc.)        : ")
department = input("Department                          : ")

engineering_college = input("Engineering College                 : ")
engineering_cgpa = input("Engineering CGPA                    : ")
pass_out_year = input("Pass Out Year                       : ")

intermediate_college = input("Intermediate College                : ")
intermediate_percentage = input("Intermediate Percentage             : ")

school_name = input("School Name                         : ")
school_percentage = input("School Percentage                   : ")

# ============================================================
# 5. PROJECTS
# ============================================================

total_projects = input("\nTotal Projects                      : ")
projects = input("Project Names (comma separated)     : ")

# ============================================================
# 6. INTERNSHIP
# ============================================================

internship = input("\nInternship Details                  : ")

# ============================================================
# 7. CERTIFICATIONS
# ============================================================

certifications = input("\nCertifications                      : ")

# ============================================================
# 8. ACHIEVEMENTS
# ============================================================

achievements = input("\nAchievements                        : ")

# ============================================================
# 9. LANGUAGES
# ============================================================

languages = input("\nLanguages Known                     : ")

# ============================================================
# 10. INTERESTS / HOBBIES
# ============================================================

hobbies = input("\nInterests / Hobbies                 : ")

# ============================================================
# PRINT RESUME
# ============================================================

print("\n")
print("=" * 80)
print(full_name.upper().center(80))
print("=" * 80)

# ------------------------------------------------------------
# Contact Information
# ------------------------------------------------------------

print("\n1. CONTACT INFORMATION")
print("-" * 80)
print(f"Email            : {email}")
print(f"Mobile           : {mobile}")
print(f"LinkedIn         : {linkedin}")
print(f"GitHub           : {github}")
print(f"Portfolio        : {portfolio}")

# ------------------------------------------------------------
# Professional Summary
# ------------------------------------------------------------

print("\n2. PROFESSIONAL SUMMARY")
print("-" * 80)
print(summary)

# ------------------------------------------------------------
# Technical Skills
# ------------------------------------------------------------

print("\n3. TECHNICAL SKILLS")
print("-" * 80)
print(f"Programming Languages : {programming_languages}")
print(f"Data Science          : {data_science}")
print(f"Machine Learning      : {machine_learning}")
print(f"Deep Learning         : {deep_learning}")
print(f"Database              : {database}")
print(f"Tools & Technologies  : {tools}")
print(f"Soft Skills           : {soft_skills}")

# ------------------------------------------------------------
# Education
# ------------------------------------------------------------

print("\n4. EDUCATION")
print("-" * 80)

print("\nEngineering")
print(f"Program          : {program}")
print(f"Department       : {department}")
print(f"College          : {engineering_college}")
print(f"CGPA             : {engineering_cgpa}")
print(f"Pass Out Year    : {pass_out_year}")

print("\nIntermediate")
print(f"College          : {intermediate_college}")
print(f"Percentage       : {intermediate_percentage}")

print("\nSchool")
print(f"School           : {school_name}")
print(f"Percentage       : {school_percentage}")

# ------------------------------------------------------------
# Projects
# ------------------------------------------------------------

print("\n5. PROJECTS")
print("-" * 80)
print(f"Total Projects   : {total_projects}")
print(f"Projects         : {projects}")

# ------------------------------------------------------------
# Internship
# ------------------------------------------------------------

print("\n6. INTERNSHIP")
print("-" * 80)
print(internship)

# ------------------------------------------------------------
# Certifications
# ------------------------------------------------------------

print("\n7. CERTIFICATIONS")
print("-" * 80)
print(certifications)

# ------------------------------------------------------------
# Achievements
# ------------------------------------------------------------

print("\n8. ACHIEVEMENTS")
print("-" * 80)
print(achievements)

# ------------------------------------------------------------
# Languages
# ------------------------------------------------------------

print("\n9. LANGUAGES")
print("-" * 80)
print(languages)

# ------------------------------------------------------------
# Interests / Hobbies
# ------------------------------------------------------------

print("\n10. INTERESTS / HOBBIES")
print("-" * 80)
print(hobbies)

print("\n" + "=" * 80)
print("END OF RESUME".center(80))
print("=" * 80)