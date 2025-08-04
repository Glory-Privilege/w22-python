with open("python.txt", 'w') as f: # 'w','r','a'
    f.write("Success\n")
    f.write("Devops\n")

with open("python.txt", 'r') as f1:
    print(f1.readlines())
         
    jenkins_url= 'http://44.203.250.243:8080/'
    jenkins_username='devops' 
    jenkins_pass='devops'
    