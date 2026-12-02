#Smart Username & College Email Generator!

print("---------------------------------------------------")
print("           GITHUB USERNAME & EMAIL GENERATOR                       ")
print("--------------------------------------------------")
full_name = input("enter your name  : ")
college_name = input("enter your college_name : ")
birth_year = input("enter your birth_year : ")
clean_name = full_name.strip().lower()
clean_college_name = college_name.strip().lower()
clean_birth_year = birth_year.strip().lower()
name_underscore = clean_name.replace(" ","_")
github_user = name_underscore + "_" + clean_birth_year
print("github username : ",github_user)
name_dot = clean_name.replace(" ", ".")
college_no_space = clean_college_name.replace(" ", "")

college_email = name_dot + "@" + college_no_space +".edu.com" 
print("college email :",college_email)
name_no_space = clean_name.replace(" ", "")
short_handle = "@"+name_no_space+clean_birth_year
print("short handle :",short_handle)

print("-----------------------------------------------------")

