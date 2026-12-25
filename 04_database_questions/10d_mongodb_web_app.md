# 10d – Web Application with MongoDB (Python and Java)

A small **REST API** for students. The browser or phone app sends HTTP requests, our program talks to MongoDB, and JSON goes back.

```mermaid
flowchart LR
    B[Browser / phone / Postman] -->|HTTP + JSON| A[Our program<br/>Flask or Spring Boot]
    A -->|driver| M[(MongoDB)]
    M --> A --> B
```

| Action | HTTP | Address | MongoDB |
|---|---|---|---|
| Create | `POST` | `/students` | `insertOne` |
| Read | `GET` | `/students` | `find` |
| Update | `PUT` | `/students/<id>` | `updateOne` |
| Delete | `DELETE` | `/students/<id>` | `deleteOne` |

## 1. Python: Flask + PyMongo

```bash
pip install flask pymongo
```

```python
from flask import Flask, request, jsonify
from pymongo import MongoClient
from bson import ObjectId

app = Flask(__name__)
client = MongoClient("mongodb://localhost:27017")     # one client for the whole app
students = client.college.students


def to_json(s):
    s["_id"] = str(s["_id"])                # ObjectId is not JSON, so make it text
    return s


@app.post("/students")                      # CREATE
def add():
    data = request.get_json()
    if not data.get("name"):
        return jsonify(error="name is required"), 400
    student = {"name": data["name"], "marks": data.get("marks", 0)}
    result = students.insert_one(student)
    return jsonify(id=str(result.inserted_id)), 201


@app.get("/students")                       # READ all
def get_all():
    return jsonify([to_json(s) for s in students.find()])


@app.put("/students/<id>")                  # UPDATE
def update(id):
    marks = request.get_json()["marks"]
    result = students.update_one({"_id": ObjectId(id)}, {"$set": {"marks": marks}})
    if result.matched_count == 0:
        return jsonify(error="not found"), 404
    return jsonify(message="updated")


@app.delete("/students/<id>")               # DELETE
def delete(id):
    result = students.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        return jsonify(error="not found"), 404
    return jsonify(message="deleted")


if __name__ == "__main__":
    app.run()
```

### Try it

| Request | Status | Answer |
|---|---|---|
| `POST /students` with `{"name": "Arun", "marks": 80}` | 201 | `{"id": "658..."}` |
| `POST /students` with `{}` | 400 | `{"error": "name is required"}` |
| `PUT /students/658...` with `{"marks": 95}` | 200 | `{"message": "updated"}` |
| `GET /students` | 200 | `[{"_id": "658...", "marks": 95, "name": "Arun"}]` |
| `DELETE /students/658...` | 200 | `{"message": "deleted"}` |
| The same `DELETE` again | 404 | `{"error": "not found"}` |

### Three things to notice
- **One `MongoClient`** for the whole app. It keeps a **pool** of connections. Creating one for each request is slow.
- **`ObjectId(id)`**: the id comes as text, but MongoDB stores an ObjectId. Without the conversion, nothing is found. A badly written id raises an error, so a real app also catches `InvalidId` and answers 400.
- We pick `name` and `marks` ourselves. **Never save the whole request**, because a user could add `"role": "admin"`.

## 2. Java: Spring Boot + Spring Data MongoDB

Add `spring-boot-starter-web` and `spring-boot-starter-data-mongodb`. The database address goes in `application.properties` (the property name depends on the Spring Boot version).

```java
@Document("students")                       // one document of the "students" collection
public class Student {
    @Id
    private String id;
    private String name;
    private int marks;
    // getters and setters
}

public interface StudentRepository extends MongoRepository<Student, String> {
    List<Student> findByMarksGreaterThan(int marks);    // Spring writes the query from the name
}

@RestController
@RequestMapping("/students")
public class StudentController {
    private final StudentRepository repo;

    public StudentController(StudentRepository repo) {  // Spring gives the repository
        this.repo = repo;
    }

    @PostMapping
    public Student add(@RequestBody Student s) {
        return repo.save(s);
    }

    @GetMapping
    public List<Student> all() {
        return repo.findAll();
    }

    @DeleteMapping("/{id}")
    public void delete(@PathVariable String id) {
        repo.deleteById(id);
    }
}
```

### Without Spring: the plain Java driver

```java
try (MongoClient client = MongoClients.create("mongodb://localhost:27017")) {
    MongoCollection<Document> students = client.getDatabase("college").getCollection("students");

    students.insertOne(new Document("name", "Arun").append("marks", 80));

    for (Document d : students.find(Filters.gte("marks", 70))) {
        System.out.println(d.getString("name"));
    }

    students.updateOne(Filters.eq("name", "Arun"), Updates.set("marks", 95));
    students.deleteOne(Filters.eq("name", "Arun"));
}
```

## 3. Python vs Java

| | Flask + PyMongo | Spring Boot |
|---|---|---|
| Code | Very short | More classes |
| Document is | A dictionary | A Java object |
| Queries | You write them | Many are made from the method name |
| Good for | Small services, fast start | Large company applications |

## Scenario
**"Your student API is slow when 1000 users open it together, and sometimes it fails when a database server restarts. What do you check?"**

1. **Connections:** is a new `MongoClient` created for each request? Make one and share it.
2. **`GET /students` returns everything:** add pages with `limit`, and send only the needed fields.
3. **Index:** run `.explain()`. If it says `COLLSCAN`, add an index on the searched field.
4. **Restarts:** connect with **all** replica set addresses: `mongodb://a,b,c/?replicaSet=rs0`. The driver then finds the new primary itself, and it repeats a failed write once (**retryable writes**).

## Say this in the interview
> "I expose REST endpoints for create, read, update and delete. In Python I use Flask with PyMongo, and in Java I use Spring Boot with a MongoRepository. The app keeps one client with a connection pool. I check the input before saving, return the right status codes such as 201, 400 and 404, and connect with the replica set address so the app survives when the primary changes."

## Questions
1. **What is a driver?** The library that lets your language talk to the database.
2. **Why one MongoClient?** It has a connection pool. Opening a connection for each request is slow.
3. **Why convert the id to ObjectId?** Text and ObjectId are different types, so they never match.
4. **Is MongoDB safe from injection?** Not automatically. If a user sends `{"$ne": null}` as a password and you put it straight in the query, it matches everything. Check that the input is text.
5. **PUT vs POST?** PUT changes something at a known address and can be repeated safely. POST creates a new one each time.
