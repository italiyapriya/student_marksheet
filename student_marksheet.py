import mysql.connector as mysql

db_connection = mysql.connect(
    host="localhost",
    user="root",
    password="root"
)

db_cursor = db_connection.cursor()

db_cursor.execute("CREATE DATABASE student_database")
db_cursor.execute("USE student_database")

db_cursor.execute("""
CREATE TABLE student_details (
    student_id INT,
    student_name VARCHAR(50),
    gender VARCHAR(10),
    class_section VARCHAR(10)
)
""")

db_cursor.execute("""
CREATE TABLE student_marks (
    student_id INT,
    subject_name VARCHAR(50),
    marks_obtained INT
)
""")

db_cursor.execute("INSERT INTO student_details VALUES (1,'A','Male','10A')")
db_cursor.execute("INSERT INTO student_details VALUES (2,'B','Female','10A')")
db_cursor.execute("INSERT INTO student_details VALUES (3,'C','Male','10B')")
db_cursor.execute("INSERT INTO student_details VALUES (4,'D','Female','10B')")

db_cursor.execute("INSERT INTO student_marks VALUES (1,'Math',80)")
db_cursor.execute("INSERT INTO student_marks VALUES (2,'Math',60)")
db_cursor.execute("INSERT INTO student_marks VALUES (3,'Math',90)")
db_cursor.execute("INSERT INTO student_marks VALUES (4,'Math',70)")

db_connection.commit()

print("\nAverage Marks Per Student:")
db_cursor.execute("""
SELECT student_id, AVG(marks_obtained) 
FROM student_marks 
GROUP BY student_id
""")
average_results = db_cursor.fetchall()
for record in average_results:
    print(record)

print("\nTop Performing Student:")
db_cursor.execute("""
SELECT student_id, SUM(marks_obtained) as total_marks
FROM student_marks
GROUP BY student_id
ORDER BY total_marks DESC
LIMIT 1
""")
top_student = db_cursor.fetchall()
print(top_student)

print("\nPass/Fail Status:")
db_cursor.execute("""
SELECT student_id,
CASE 
    WHEN marks_obtained >= 70 THEN 'Pass'
    ELSE 'Fail'
END as result
FROM student_marks
""")
pass_fail_results = db_cursor.fetchall()
for record in pass_fail_results:
    print(record)

db_connection.close()
