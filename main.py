import requests
from bs4 import BeautifulSoup
import json 
URL = "https://altibbi.com/%D8%A7%D9%84%D8%AF%D9%84%D9%8A%D9%84-%D8%A7%D9%84%D8%B7%D8%A8%D9%8A/%D8%A7%D9%84%D9%83%D9%88%D9%8A%D8%AA#google_vignette"
try:
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(URL, headers=headers)
    response.raise_for_status()  

except requests.exceptions.RequestException as e:
    print(f"error {e}")
    exit()

soup = BeautifulSoup(response.text, 'html.parser')

doctors = soup.find_all("div",class_= "doctor-location-details mt-10 col-md-4 col-7 mr-0")

doctors_list = []
BASE_URL = "https://www.altibbi.com" 
for doctor in doctors:
    full_url= BASE_URL + doctor.find_all("a")[0]['href']
    print(full_url)
    response = requests.get(full_url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text,"html.parser")
        doctors = soup.find_all("div",class_="box-info-section extra-space")
        doctors_list.append(doctors)



clinet_need = []
for doctor in doctors_list:
    # how to get the phone 
    phone_list = doctor[0].find_all("a",class_="phone full-phone d-none")
    if len(phone_list) > 0:
        phone = phone_list[0].contents[0].strip()
    #phone = phone.contents[0].strip()
    # how to get the name 
    name = doctor[0].find_all("h1",class_="font-bold primary-altibbi")[0]
    name = name.contents[0].strip()
    #city 
    city = doctor[0].find_all("p",class_="city font-bold")
    city = city[0].contents[0].strip()
    # specialty
    specialty= doctors[0].find_all('a',class_="specialities")
    specialty = specialty[0].contents[0].strip()

    output = {
        "name":name,
        "phone":phone,
        "city":city,
        "specialty":specialty
    }
    clinet_need.append(output)

with open("fisal.json","w",encoding='utf-8') as json_file:
    json.dump(clinet_need,json_file,ensure_ascii=False)