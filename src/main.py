from sqlalchemy import create_engine, Column, INTEGER, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker


# Create database connection
engine = create_engine("sqlite:///Student.db", echo=True)

# Create base class
Base = declarative_base()


# Define Student table
class Student(Base):
    __tablename__ = "Student"

    id = Column(INTEGER, primary_key=True)  # Student ID
    name = Column(String, nullable=False)    # Student name
    score = Column(Float)                    # Student score


# Create table in database
Base.metadata.create_all(engine)

# Create database session
st = sessionmaker(bind=engine)
session = st()


# --------------------------------
# CREATE: Add new students
# --------------------------------

# Create new student objects
# obj1 = Student(name='Sara', score=19.5)

# Add student to database
# session.add(obj1)

# Save changes
# session.commit()


# Create 15 student objects
# obj1 = Student(name='Ali', score=18.5)
# obj2 = Student(name='Reza', score=17)
# obj3 = Student(name='Mina', score=19.5)
# obj4 = Student(name='Nima', score=16)
# obj5 = Student(name='Sara', score=20)
# obj6 = Student(name='Amir', score=14.5)
# obj7 = Student(name='Zahra', score=18)
# obj8 = Student(name='Arman', score=15.5)
# obj9 = Student(name='Maryam', score=19)
# obj10 = Student(name='Sina', score=13)
# obj11 = Student(name='Neda', score=17.5)
# obj12 = Student(name='Mohammad', score=16.5)
# obj13 = Student(name='Parisa', score=20)
# obj14 = Student(name='Hamed', score=12)
# obj15 = Student(name='Elham', score=18.5)

# Add all students to database
# session.add_all([
#     obj1, obj2, obj3, obj4, obj5,
#     obj6, obj7, obj8, obj9, obj10,
#     obj11, obj12, obj13, obj14, obj15
# ])

# Save all students
# session.commit()


# --------------------------------
# READ: Display all students
# --------------------------------

# Get all students from database
student_obj = session.query(Student).all()

# Print student information
for item in student_obj:
    print(item.id)
    print(item.name)
    print(item.score)
    print('--' * 20)


# --------------------------------
# UPDATE: Change student score
# --------------------------------

# Find student by ID
student_obj = session.query(Student).filter_by(id=1).first()

# Check if student exists
if student_obj != None:

    # Update student score
    student_obj.score = 20

    # Save changes
    session.commit()


# --------------------------------
# DELETE: Remove a student
# --------------------------------

# Find student by ID
student_obj = session.query(Student).filter_by(id=2).first()

# Check if student exists
if student_obj != None:

    # Delete student from database
    session.delete(student_obj)

    # Save changes
    session.commit()


# --------------------------------
# TEST: Check if student was deleted
# --------------------------------

# Search for student with ID 2
test = session.query(Student).filter_by(id=2).first()

# Print result (None means student was deleted)
print(test)

# --------------------------------
# READ TEST: Display all students
# --------------------------------

students = session.query(Student).all()

for item in students:
    print(item.id, item.name, item.score)


# --------------------------------
# CREATE TEST: Add a new student
# --------------------------------

# Check if Hassan already exists
student = session.query(Student).filter_by(name='Hassan').first()

if student == None:
    obj = Student(name='Hassan', score=18.5)

    session.add(obj)
    session.commit()

    print("Student added successfully!")


# --------------------------------
# UPDATE TEST: Update student score
# --------------------------------

# Find Hassan
student = session.query(Student).filter_by(name='Hassan').first()

if student != None:
    student.score = 20
    session.commit()

    print("Student updated successfully!")
else:
    print("Student not found!")


# --------------------------------
# DELETE TEST: Delete a student
# --------------------------------

# Find Hassan
student = session.query(Student).filter_by(name='Hassan').first()

if student != None:
    session.delete(student)
    session.commit()

    print("Student deleted successfully!")
else:
    print("Student not found!")


# --------------------------------
# VERIFY DELETE: Check if student exists
# --------------------------------

test = session.query(Student).filter_by(name='Hassan').first()

print("Delete test result:", test)