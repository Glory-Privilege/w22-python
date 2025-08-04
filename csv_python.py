import csv

with open("test.csv", 'w', newline='') as f:
    writer = csv.writer(f)   
    HEADER=['name', 'cell', 'Profession', 'Email']
    writer.writerow(HEADER)
    writer.writerow(['Glory', '2407229451', 'DevOps Engineer', 'yaloke2007@gmail.com'])

