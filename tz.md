Homework: DRF (Student–Course–Teacher)

Цель

Реализовать API с:

nested serializer

validation

write_only / read_only

get_<field>



---

Модели

1. Teacher

name (string)

experience (integer, лет)



---

2. Course

title (string)

price (integer)

teacher (ForeignKey → Teacher)



---

3. Student

name (string)

age (integer)

course (ForeignKey → Course)



---

Требования к Serializer (Student)

1. Nested serializer

При GET:

должен возвращаться Course (вложенно)

внутри Course должен быть Teacher (вложенно)


(двойной nested)


---

2. write_only

При POST:

принимать только:

course_id




---

3. read_only

course → read_only

(внутри уже teacher тоже автоматически read_only)



---

4. get_<field>

Добавить поле:

course_info → "CourseTitle - TeacherName"



---

5. Validation

Полевая:

age > 10

price у курса > 0


Общая:

имя студента не короче 3 символов



---

API

1. GET /students/

Возвращает:

student

вложенный course

вложенный teacher

course_info



---

2. POST /students/

Принимает:

{
  "name": "Ali",
  "age": 18,
  "course_id": 1
}


---

Ожидаемый результат (GET)

{
  "id": 1,
  "name": "Ali",
  "age": 18,
  "course": {
    "id": 1,
    "title": "Python",
    "price": 500,
    "teacher": {
      "id": 1,
      "name": "John",
      "experience": 5
    }
  },
  "course_info": "Python - John"
}
