class Hospital:

    def __init__(self,hospitalid, hositalname, hospitallocation ):
        self.hospital_id = hospitalid
        self.hospital_name = hositalname   
        self.hospital_location = hospitallocation

    def get_hospital_details(self):
        return {
            'hospital id' : self.hospital_id,
            'hospital name' : self.hospital_name,
            'hospital location' : self.hospital_location

            }
    
class Department(Hospital):

    def __init__(self, departmentid, departmentname, hospitalid, hospitalname, hospitallocation):
            super().__init__(hospitalid, hospitalname, hospitallocation)
            self.department_id = departmentid
            self.department_name = departmentname
        
    def get_department_details(self):
            return {
                'department_id': self.department_id,
                'department_name': self.department_name,
                
                }
        

class Doctor(Department):
    def __init__(self, doctorid, doctorname, doctorpecialization, departmentid, departmentname, hospitalid, hospitalname, hospitallocation):
                super().__init__(departmentid, departmentname, hospitalid, hospitalname, hospitallocation)
                self.doctor_id =  doctorid
                self.doctor_name = doctorname
                self.doctor_specialization = doctorpecialization
    def get_doctor_details(self):
                return {
                    'doctor_id': self.doctor_id,
                    'doctor_name': self.doctor_name,
                    'doctor_specialization': self.doctor_specialization
                }
            
class Patient(Doctor):
    def __init__(self, patientid, patientname, problem, patientage,doctorid, doctorname, specialization, departmentid, departmentname, hospitalid, hospitalname, hospitallocation,consultationfee, medicinefee ):
                super().__init__(doctorid, doctorname, specialization, departmentid, departmentname, hospitalid, hospitalname, hospitallocation)
                self.patient_id = patientid
                self.patient_name = patientname
                self.patient_problem = problem
                self.patient_age = patientage
                self.consultation_fee = consultationfee
                self.medicine_fee = medicinefee

    

    def get_patient_details(self):
              return {
                'patient_id': self.patient_id,
                'patient_name': self.patient_name,
                'patient_age': self.patient_age,
                'patient_problem': self.patient_problem,
                'consultation_fee': self.consultation_fee,
                'medicine_fee': self.medicine_fee
              }
    
    def calculate_total_bill(self):
           return  (
                  self.consultation_fee +
            (self.room_charge_per_day * self.days_admitted) +
            self.medicine_charge
                  
           )
                  
    
    def get_patient_bill_details(self):
           return(
                {
                    'patient_id': self.patient_id,
                    'patient_name': self.patient_name,
                    'patient_age': self.patient_age,
                    'consultation_fee': self.consultation_fee,
                    'medicine_fee': self.medicine_fee,
                    'total_bill': self.calculate_total_bill()
                }
           )
           
    
    
    
p1 = Patient(
     patientid='p_101',
    patientname='Rahul',
    patientage=32,
    problem='Heart Problem',
  
    consultationfee=500,
    medicinefee=1500,

    doctorid='doc_201',
    doctorname='Dr. Sharma',
    specialization='Cardiologist',

    departmentid='d_301',
    departmentname='Cardiology',

    hospitalid='h_401',
    hospitalname='City Hospital',
    hospitallocation='Nagpur'   )


print (p1.get_hospital_details())
print(p1.get_department_details())
print(p1.get_doctor_details())
print(p1.get_patient_details())