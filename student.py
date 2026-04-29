class StudentDatabase:
    student_list = []
    @classmethod
    def add_student(cls,Student):
        cls.student_list.append(Student)




class Student:
    en = []
    all_en = []
    def __init__(self,student_id,name,department,is_enrolled):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.is_enrolled = is_enrolled
        Student.all_en.append(self.student_id)
        
    def enroll_student(self,id):
        # if id not in Student.all_en:
        #     print('\nWrong student id\n\n')
        if id not in Student.en:
            Student.en.append(id)
            self.is_enrolled = True
            print('\nEnroll success\n\n')
        else:
            print('\nYou are already enrolled\n\n')
            
            
    def drop_student(self,id):
        # if id not in Student.all_en:
        #     print('\nWrong id\n\n') 
        
        if id not in Student.en:
            print('\nThis student has not been enrolled.\n\n')
        else:
            Student.en.remove(id)
            self.is_enrolled = False 
            print('\nThe student has been successfully banned\n\n')
        
    @classmethod
    def view_student_info(cls):
        print('\n----------------------------------------------------------')
        for x in StudentDatabase.student_list:
            print(f'{x.student_id} \t {x.name} \t {x.department} \t {x.is_enrolled}')
        print('----------------------------------------------------------\n')
    


    

s1 = Student(11,'Reon','CST',False)
s2 = Student(10,'Meghna','LLB',False)
s3 = Student(1,'yoyo','BBA',False)
s4 = Student(20,'alu','Markamara',False)
# student_tuple = {student1,student2,student3,student4}

ss = StudentDatabase()
ss.add_student(s1)
ss.add_student(s2)
ss.add_student(s3)
ss.add_student(s4)
# for x in ss.student_list:
#     print(x.name)







while True:
    print('===================================================================')
    print('=======================                        ')
   
    
    print('1. View All Students ')
    print('2. Enroll Student')
    print('3. Drop Student')
    print('4. Exit')
    
    
    print('=======================                        ')
    print('===================================================================')
    option = int(input('Choose your option: '))
    
    if option == 1:
        # student1.view_student_info()
        # for x in student_tuple:
        Student.view_student_info()
    elif option == 2: 
        id = int(input('Enter student id : '))
        pawa_geche = False
        for x in StudentDatabase.student_list:
            if x.student_id == id:
                x.enroll_student(id)
                pawa_geche = True
                break
        if pawa_geche == False:
            print('\nWrong id\n\n')
            
                
    elif option == 3:
        drop_student_id = int(input('Enter student id: '))
        pawa_geche = False
        for x in StudentDatabase.student_list:
            if x.student_id == drop_student_id:
                x.drop_student(drop_student_id)
                pawa_geche = True
                break
        if pawa_geche == False:
            print('\nWrong id\n\n')
    elif option == 4:
        break
    
    
