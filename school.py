import mysql.connector

stdDB = mysql.connector.connect(
    host="localhost",
    user="root",
    password="******")

mycursor = stdDB.cursor()
mycursor.execute("create database if not exists school")
mycursor.execute("use school")
mycursor.execute(
    "CREATE TABLE if not exists stud_rec(admno int primary key,stud_name varchar(50) not null,Class int,Section varchar(2),fee int)")
mycursor.execute(
    "CREATE TABLE if not exists teacher_rec(empno int primary key,teacher_name varchar(50) not null,Subject varchar(20),Salary int)")
mycursor.execute(
    "CREATE TABLE if not exists club_rec(club_code int primary key,club_name varchar(50),empno int,teacher_name varchar(50) not null,members int)")
stdDB.commit()

def display_menu1():
    print('Choose the table to work on')
    print("1.Student Table")
    print("2.Teacher Table")
    print("3.Clubs Table")
    print("4.Quit")

def display_menu2():
    print('What would you like to do')
    print("1.Add record")
    print("2.view records")
    print("3.Search record")
    print("4.Update records")
    print("5.Delete record")
    print("6.Quit")
    


def add_record():
    print("Adding record")
    if choice1 in ['1','Student Table','Student table','student table','Student','student']:
        admno = int(input("Enter admnono: "))
        stud_name = input("Enter Student Name: ")
        Class = int(input("Enter Class: "))
        Section = input("Enter Section of the Student: ")
        fee = int(input("Enter fee of student: "))
        mycursor.execute(
            "insert into stud_rec (admno,stud_name,Class,Section,fee) VALUES ('%d','%s','%d','%s','%d')" % (admno, stud_name, Class, Section, fee))
        view_records()
        stdDB.commit()
    elif choice1 in ['2','Teacher Table','Teacher table','teacher table','Teacher','teacher']:
        empno = int(input("Enter employee number: "))
        teacher_name = input("Enter Teacher Name: ")
        Subject = input("Enter subject taught: ")
        Salary = int(input("Enter salary of teacher: "))
        mycursor.execute(
            "insert into teacher_rec (empno,teacher_name,Subject,Salary) VALUES ('%d','%s','%s','%d')" % (empno, teacher_name, Subject, Salary))
        view_records()
        stdDB.commit()
    elif choice1 in ['3','Club','Clubs','club','clubs','Clubs Table','clubs table','Clubs table']:
        club_code = int(input('Enter Club code: '))
        club_name = input('Enter Club name: ')
        empno = int(input("Enter employee number(of teacher incharge): "))
        teacher_name = input("Enter Teacher Name(of teacher incharge): ")
        members = int(input('Enter number of people in the club: '))
        mycursor.execute(
            "insert into club_rec (club_code,club_name,empno,teacher_name,members) VALUES ('%d','%s','%d','%s','%d')" % (club_code, club_name, empno, teacher_name, members))
        view_records()
        stdDB.commit()

    print("Data Saved")


def view_records():

    if choice1 in ['1','Student Table','Student table','student table','Student','student']:
        print("{:<120}".format(80*"*"))
        print("{:<2}{:<5}{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}".format('!','SNo','|','ADMISSION NO.','|','name:','|','Class-Section:','|','Fees:','!'))
        print("{:<120}".format(80*"-"))
        mycursor.execute("select*from stud_rec")
        u = mycursor.fetchall()
        stdDB.commit()
        c=1
        for admno, stud_name, Class, Section, fee in u:
            print("{:<2}{:<5}{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}".format('!',c,'|',admno,'|',stud_name,'|',str(Class)+Section,'|',fee,'!'))
            c+=1
        stdDB.commit()
        print("{:<120}".format(80*"*"))


    elif choice1 in ['2','Teacher Table','Teacher table','teacher table','Teacher','teacher']:
        print("{:<120}".format(80*"*"))
        print("{:<2}{:<5}{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}".format('!','SNo','|','Employee Number','|','Name','|','Subject','|','Salary','!'))
        print("{:<120}".format(80*"-"))
        mycursor.execute("select*from teacher_rec")
        u = mycursor.fetchall()
        stdDB.commit()
        c=1
        for empno, teacher_name, Subject, Salary in u:
            print("{:<2}{:<5}{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}".format('!',c,'|',empno,'|',teacher_name,'|',Subject,'|',Salary,'!'))
            c+=1
        stdDB.commit()
        print("{:<120}".format(80*"*"))


    elif choice1 in ['3','Club','Clubs','club','clubs','Clubs Table','clubs table','Clubs table']:
        print("{:<120}".format(95*"*"))
        print("{:<2}{:<5}{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}{:<13}{:<2}".format('!','SNo','|','Club code','|','Club Name','|','Employee Number','|','Teacher Name','|','Members','!'))
        print("{:<120}".format(95*"-"))
        mycursor.execute("select*from club_rec")
        u = mycursor.fetchall()
        stdDB.commit()
        c=1
        for club_code, club_name, empno, teacher_name, members in u:
            print("{:<2}{:<5}{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}{:<13}{:<2}".format('!',c,'|',club_code,'|',club_name,'|',empno,'|',teacher_name,'|',members,'!'))
            c+=1
        stdDB.commit()
        print("{:<120}".format(95*"*"))



def search_records():

    if choice1 in ['1','Student Table','Student table','student table','Student','student']:
        print("Search record")
        admno = input("Enter admno: ")
        mycursor.execute("select*from stud_rec where admno=" + admno)
        for i in mycursor:
            admno, stud_name, Class, Section, fee = i
            print("{:<120}".format(80*"*"))
            print("{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}".format('!','ADMISSION NO.','|','name:','|','Class-Section:','|','Fees:','!'))
            print("{:<120}".format(80*"-"))
            print("{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}".format('!',admno,'|',stud_name,'|',str(Class)+Section,'|',fee,'!'))
            print("{:<120}".format(80*"*"))
        stdDB.commit()


    elif choice1 in ['2','Teacher Table','Teacher table','teacher table','Teacher','teacher']:
        print("Search record")
        empno = input("Enter empno: ")
        mycursor.execute("select*from teacher_rec where empno=" + empno)
        for i in mycursor:
            empno, teacher_name, Subject, Salary = i
            print("{:<120}".format(80*"*"))
            print("{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}".format('!','EMPLOYEE NUMBER','|','Name','|','Subject','|','Salary:','!'))
            print("{:<120}".format(80*"-"))
            print("{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}".format('!',empno,'|',teacher_name,'|',Subject,'|',Salary,'!'))
            print("{:<120}".format(80*"*"))
        stdDB.commit()


    elif choice1 in ['3','Club','Clubs','club','clubs','Clubs Table','clubs table','Clubs table']:
        print("Search record")
        club_code = input("Enter Club code: ")
        mycursor.execute("select*from club_rec where club_code=" + club_code)
        for i in mycursor:
            club_code, club_name, empno, teacher_name, members = i
            print("{:<120}".format(95*"*"))
            print("{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}{:<13}{:<2}".format('!','Club code','|','Club Name','|','Employee number','|','Teacher name','|','Members','!'))
            print("{:<120}".format(95*"-"))
            print("{:<2}{:<16}{:<2}{:<17}{:<2}{:<18}{:<2}{:<13}{:<2}{:<13}{:<2}".format('!',club_code,'|',club_name,'|',empno,'|',teacher_name,'|',members,'!'))
            print("{:<120}".format(95*"*"))
        stdDB.commit()

def update_record():

    if choice1 in ['1','Student Table','Student table','student table','Student','student']:
        admno = input("Enter Student admno : ")
        new_Class = input("Enter Class of the student: ")
        new_fee = input("Enter fee of the student: ")
        query1 = "update stud_rec set Class={} where admno={}".format(new_Class, admno)
        query2 = "update stud_rec set fee={} where admno={}".format(new_fee, admno)
        mycursor.execute(query1)
        mycursor.execute(query2)
        print("DATA SUCCESSFULLY UPDATED")
        view_records()
        stdDB.commit()


    elif choice1 in ['2','Teacher Table','Teacher table','teacher table','Teacher','teacher']:
        empno = input("Enter Employee number: ")
        new_Salary = input("Enter new Salary of the teacher: ")
        query = "update teacher_rec set Salary={} where empno={}".format(new_Salary, empno)
        mycursor.execute(query)
        print("DATA SUCCESSFULLY UPDATED")
        view_records()
        stdDB.commit()


    elif choice1 in ['3','Club','Clubs','club','clubs','Clubs Table','clubs table','Clubs table']:
        club_code = input("Enter Club code: ")
        new_members = int(input("Enter new total number of members: "))
        query = "update club_rec set members={} where club_code={}".format(new_members, club_code)
        mycursor.execute(query)
        print("DATA SUCCESSFULLY UPDATED")
        view_records()
        stdDB.commit()


def delete_record():
    if choice1 in ['1','Student Table','Student table','student table','Student','student']:
        admno = input("Enter The admno: ")
        query = "delete from stud_rec where admno={}".format(admno)
        mycursor.execute(query)
        print("Data Deleted Successfully")
        view_records() 
        stdDB.commit()
    elif choice1 in ['2','Teacher Table','Teacher table','teacher table','Teacher','teacher']:
        empno = input("Enter The employee number: ")
        query = "delete from teacher_rec where empno={}".format(empno)
        mycursor.execute(query)
        print("Data Deleted Successfully")
        view_records() 
        stdDB.commit()
    elif choice1 in ['3','Club','Clubs','club','clubs','Clubs Table','clubs table','Clubs table']:
        club_code = input("Enter the club code: ")
        query = "delete from club_rec where club_code={}".format(club_code)
        mycursor.execute(query)
        print("Data Deleted Successfully")
        view_records() 
        stdDB.commit()


while True:
    display_menu1()
    choice1 = input("Enter your Choice: ")
    if choice1 in ['1','Student Table','Student table','student table','Student','student','2','Teacher Table','Teacher table','teacher table','Teacher','teacher','3','Club','Clubs','club','clubs','Clubs Table','clubs table','Clubs table']:
        view_records()
        while True:
            display_menu2()
            choice2 = input("Enter your Choice: ")
            if choice2 == '1':
                add_record()
            elif choice2 == '2':
                view_records()
            elif choice2 == '3':
                search_records()
            elif choice2 == '4':
                update_record()
            elif choice2 == '5':
                delete_record()
            elif choice2 == '6':
                break
    elif choice1 in ['4','exit','Exit','quit','Quit']:
        break
    else:
        print('Pls enter a valid input like table number or name')
