import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(

        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="2box7pjDkveTML2.root",
        password="Pfhbe1uAnEzOpxKP",
        database="students_task_managers",
        port=4000

    )
    return connection
