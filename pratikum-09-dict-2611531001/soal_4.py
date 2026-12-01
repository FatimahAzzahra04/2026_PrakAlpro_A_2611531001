all_students = input("Masukkan jumlah mahasiswa : ").split()
submitted =input("Masukkan jumlah yang mengumpulkan : ").split()

set_students = set(all_students)
set_submitted = set(submitted)

count_submitted = len(set_students & set_submitted)
count_not_submitted = set_students - set_submitted

print("Submitted: ", count_submitted , "students")
print("Not submitted: ", len(count_not_submitted), "students" )

for student in set_students:
   if student not in set_submitted:
      print(student)