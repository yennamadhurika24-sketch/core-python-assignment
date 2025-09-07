def patient_manage(patients,disease):
    result=[]
    for i in p:
        if i['disease'].lower()==disease.lower():
            result.append(i['name'])
    return result
p=[]
n=int(input("No.of patients="))
for i in range(n):
    name=input("Enter name:")
    Age=int(input("enter age="))
    disease=input("enter disease=")
    p.append({'name':name,'Age':Age,'disease':disease})
search_disease=input("enter disease to search=")
print("Patients with ",search_disease,"=",patient_manage(p,search_disease))