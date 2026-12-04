from flask import Flask, request, redirect,render_template,session

from db_config import get_database_connection

app = Flask(__name__)

app.secret_key = 'students_task_managers'

# Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():


    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        # Create database connection
        connection = get_database_connection()

        # Create cursor object
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT * FROM users
            WHERE username = %s AND password = %s
        """

        cursor.execute(query, (username, password))

        user = cursor.fetchone()

        cursor.close()
        connection.close()

        # Check user authentication
        if user:

            session['user_id'] = user['user_id']
            session['full_name'] = user['full_name']

            return redirect('/')

        else:

            return render_template(
                'login.html',
                error='Invalid Username or Password'
            )

    return render_template(
        'login.html',
        error=None
    )


# Logout Page
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/login')



# Dashboard (Home page)
@app.route('/')
def home():
    if 'user_id' not in session:
        return redirect('/login')

    connection = get_database_connection()
    cursor = connection.cursor()

    # Total Students
    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    # Total Tasks
    cursor.execute("SELECT COUNT(*) FROM tasks")
    total_tasks = cursor.fetchone()[0]

    # Total Attendance
    cursor.execute("SELECT COUNT(*) FROM attendance")
    total_attendance = cursor.fetchone()[0]

    # Total Assignments
    cursor.execute("SELECT COUNT(*) FROM student_tasks")
    total_assignments = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return render_template(
        'index.html',
        total_students=total_students,
        total_tasks=total_tasks,
        total_attendance=total_attendance,
        total_assignments=total_assignments
    )


# Add Students Page
@app.route('/add_student/', methods=['GET', 'POST'])
def add_student():
    if 'user_id' not in session:
    
        return redirect('/login')
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        course_name = request.form['course_name']
        email = request.form['email']

        connection = get_database_connection()

        cursor = connection.cursor()

        query = """INSERT INTO students (first_name, last_name, gender, mobile_number, course_name, email,admission_date) VALUES (%s, %s, %s, %s, %s, %s, CURDATE())"""

        cursor.execute(query, (first_name, last_name, gender, mobile_number, course_name, email))

        connection.commit()

        cursor.close()

        connection.close()

        return redirect('/students')

    return render_template(
        'add_student.html'
    )

#Student Page
@app.route('/students')
def students():
    if 'user_id' not in session:
    
        return redirect('/login')

    connection = get_database_connection()

    cursor = connection.cursor(dictionary=True)

    query= "SELECT * FROM students ORDER BY student_id ASC"

    cursor.execute(query)
    student_list = cursor.fetchall()

    cursor.close()

    connection.close()

    return render_template(
        'students.html',
        students=student_list

    )
#Edit Student Page
@app.route('/edit_student/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id): 
    if 'user_id' not in session:
    
        return redirect('/login') 

    #connect database connection
    connection = get_database_connection()

    #create cursor object
    cursor = connection.cursor(dictionary=True)

    #check form submission
    if request.method == 'POST':

        first_name = request.form['first_name']
        last_name = request.form['last_name']   
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        email = request.form['email']
        course_name = request.form['course_name']

        #sql Update query
        query = """
              UPDATE students SET 
              first_name=%s,
              last_name=%s, 
              gender=%s,
              mobile_number=%s,
              email=%s, 
              course_name=%s
              WHERE student_id=%s
        """ 
        #execute the query
        cursor.execute
        (
            query, 
            (
                first_name,
                last_name,
                gender,
                mobile_number,
                email,
                course_name,
                student_id
            )
       )
        #save changes
        connection.commit()

        #close cursor and connection
        cursor.close()

        connection.close()

        #redirect to students page
        return redirect('/students')

    #fetch student data from data
    query = """
            SELECT * FROM students WHERE student_id=%s
            """
    
    #execute the query
    cursor.execute(query, (student_id,))


    #fetch single student
    student = cursor.fetchone()

    #close database connection
    cursor.close()
    connection.close()

    #render edit student template
    return render_template(
        'edit_student.html',
        student=student
    )

#Delete student
#Delete student

# Delete Student
@app.route('/delete_student/<int:student_id>', methods=['GET', 'POST'])
def delete_student(student_id):
    if 'user_id' not in session:
    
        return redirect('/login')

    connection = get_database_connection()
    cursor = connection.cursor()

    try:
        # First delete student task records
        cursor.execute(
            "DELETE FROM student_tasks WHERE student_id = %s",
            (student_id,)
        )

        # Second delete attendance records
        cursor.execute(
            "DELETE FROM attendance WHERE student_id = %s",
            (student_id,)
        )

        # Finally delete student
        cursor.execute(
            "DELETE FROM students WHERE student_id = %s",
            (student_id,)
        )

        connection.commit()

        return redirect('/students')

    except Exception as e:
        connection.rollback()
        print("Delete Error:", e)
        return "Unable to delete student: " + str(e)

    finally:
        cursor.close()
        connection.close()


#attendance page
@app.route('/attendance',methods=['GET','POST'])
def attendance():
    if 'user_id' not in session:
    
        return redirect('/login')
    #create database connection

    connection=get_database_connection()

    #create cursor object

    cursor=connection.cursor(dictionary=True)

    #store attendance details in the table

    if request.method == 'POST':

        #get form data

        student_id=request.form['student_id']
        attendance_date= request.form['attendance_date']
        attendance_status=request.form['attendance_status']
        remarks=request.form['remarks']

        #SQL Insert query to add attendance details

        query="""
            INSERT INTO attendance
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
            VALUES
            (%s,%s,%s,%s)
            """
            #Execute query
        cursor.execute(
            query,
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks

            )
        )

        #save changes
        connection.commit()
        return redirect('/attendance_report')

    #Fetch all students names in the select student element
    query="""
        SELECT*FROM  students
        ORDER BY first_name ASC 
    """
    #Execute query
    cursor.execute(query)

    #fetch student
    student_list=cursor.fetchall()

    #close connection
    cursor.close()

    connection.close()

    #Load page
    return render_template(
        'attendance.html',
        students=student_list
    )


#attendance report page
@app.route('/attendance_report')
def attendance_report():
    if 'user_id' not in session:
    
        return redirect('/login')

    #create database connection

    connection=get_database_connection()

    #create cursor object
    cursor= connection.cursor(dictionary=True)

    #SQL query with INNER JOIN
    query ="""
        SELECT

            attendance.attendance_id,
            attendance.attendance_date,
            attendance.attendance_status,
            attendance.remarks,

            students.first_name,
            students.last_name,
            students.course_name

        FROM attendance

        INNER JOIN students
            ON attendance.student_id=students.student_id
        ORDER BY attendance.attendance_id DESC
    """

    #Execute query
    cursor.execute(query)

    #Fetch records
    attendance_list=cursor.fetchall()

    #close connection
    cursor.close()
    connection.close()

    #Load report page
    return  render_template(
        'attendance_report.html',
        attendance_records=attendance_list
    )

#Add task page
@app.route('/add_task',methods=['GET','POST'])
def add_task():
    if 'user_id' not in session:
    
        return redirect('/login')

    #save task
    if request.method == 'POST': 

        #Get form data
        task_name=request.form['task_name']
        task_description=request.form['task_description']
        due_date=request.form['due_date']
        maximum_marks = request.form['maximum_marks']

        #create database connection
        connection=get_database_connection()

        #create cursor object
        cursor=connection.cursor()

        #sql INSERT query
        query="""
            INSERT INTO tasks
            (
            task_name,
            task_description,
            due_date,
            maximum_marks
            )
            VALUES
            (%s,%s,%s,%s)

        """
        #Execute query
        cursor.execute(
            query,
            (
               task_name,
               task_description,
               due_date,
               maximum_marks 
            )
        )

        connection.commit()

        #close connection
        cursor.close()
        connection.close()

        #redirect to the tasks 

        return redirect('/tasks')
    return render_template('add_task.html')


#Tasks page
@app.route('/tasks')
def tasks():
    if 'user_id' not in session:
    
        return redirect('/login')

    #create database connection
    connection=get_database_connection()

    cursor=connection.cursor(dictionary=True)

    query="""
        SELECT*FROM tasks
        ORDER BY task_id DESC

    """

    #execute query

    cursor.execute(query)

    #fetch tasks

    task_list=cursor.fetchall()

    #close connection
    cursor.close()
    connection.close()

    return render_template(
        'tasks.html',
         tasks=task_list
    )
#ASSIGN TASK TO STUDENT
@app.route('/assign_task', methods=['GET', 'POST'])
def assign_task():
    if 'user_id' not in session:
    
        return redirect('/login')

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    if request.method == 'POST':

        student_id = request.form['student_id']
        task_id = request.form['task_id']
        submission_status = request.form['submission_status']
        marks_obtained = request.form.get('marks_obtained') or None
        remarks = request.form.get('remarks', '')

        query = """
            INSERT INTO student_tasks
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks,
                submission_date
            )
            VALUES (%s, %s, %s, %s, %s, CURDATE())
        """

        cursor.execute(query, (
            student_id,
            task_id,
            submission_status,
            marks_obtained,
            remarks
        ))

        connection.commit()

        cursor.close()
        connection.close()

        return redirect('/student_tasks')

    # FETCH STUDENTS
    cursor.execute("""
        SELECT * FROM students
        ORDER BY first_name ASC
    """)

    student_list = cursor.fetchall()

    # FETCH TASKS
    cursor.execute("""
        SELECT * FROM tasks
        ORDER BY task_name ASC
    """)

    task_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'assign_task.html',
        students=student_list,
        tasks=task_list
    )


# STUDENT TASKS REPORT
@app.route('/student_tasks')
def student_tasks():
    if 'user_id' not in session:
    
        return redirect('/login')

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            student_tasks.student_id,
            student_tasks.submission_status,
            student_tasks.marks_obtained,
            student_tasks.submission_date,
            student_tasks.remarks,
            students.first_name,
            students.last_name,
            tasks.task_name,
            tasks.maximum_marks

        FROM student_tasks

        INNER JOIN students
        ON student_tasks.student_id = students.student_id

        INNER JOIN tasks
        ON student_tasks.task_id = tasks.task_id

        ORDER BY student_tasks.student_task_id DESC
    """

    cursor.execute(query)
    task_records = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'student_task.html',
        task_records=task_records
    )

#Attendance summary report
@app.route('/attendance_summary')
def attendance_summary():
    if 'user_id' not in session:
    
        return redirect('/login')

    connection=get_database_connection()
    cursor=connection.cursor(dictionary=True) 
    query="""
    SELECT

    attendance_date,
    COUNT(attendance_id)AS total_records,
    SUM(
        CASE
            WHEN attendance_status='Present'
            THEN 1
            ELSE 0
        END
    )AS total_present,

    SUM(
            CASE
                WHEN attendance_status='Absent'
                THEN 1
                ELSE 0
            END
    )AS total_absent,

    SUM(
            CASE
                WHEN attendance_status='Leave'
                THEN 1
                ELSE 0
            END
    )AS total_leave

    FROM attendance

    GROUP BY attendance_date

    ORDER BY attendance_date DESC
"""
    cursor.execute(query)

    attendance_summary_records=cursor.fetchall()

    connection.close()

    return render_template(
        'attendance_summary.html',
        attendance_summary_records=attendance_summary_records
        )

#Student performace report
@app.route('/performance_report')
def performance_report():
    if 'user_id' not in session:
    
        return redirect('/login')
    #create database connection
    connection=get_database_connection()

    cursor=connection.cursor(dictionary=True)

    #SQL query with GROUP BY and aggregate functions
    query="""
    SELECT

        students.student_id,
        students.first_name,
        students.last_name,
        students.course_name,

        COUNT(student_tasks.student_task_id)AS total_tasks,

        SUM(student_tasks.marks_obtained)AS total_marks,

        AVG(student_tasks.marks_obtained)AS average_marks,

        SUM(
            CASE
                WHEN submission_status='Submitted'
                THEN 1
                ELSE 0
            END
        ) AS submitted_tasks

        FROM students
        LEFT JOIN student_tasks
        ON students.student_id = student_tasks.student_id
        GROUP BY
        
            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name

        ORDER BY total_marks DESC
        
    """
    cursor.execute(query)
    #fetch report

    performance_records=cursor.fetchall()
    cursor.close()
    connection.close()

    return render_template(
        'performance_report.html',
        performance_records=performance_records
    )



if __name__ == '__main__':
    
    app.run(debug=True)