package controller;

import java.util.List;

import dao.StudentDAO;
import model.Student;
import view.StudentView;

// CONTROLLER: the "brain in the middle".
// 1. Asks the View for input
// 2. Validates it (business rules)
// 3. Calls the DAO to touch the database
// 4. Tells the View what to show
// The Controller never writes SQL and never uses System.out directly.
public class StudentController {

    private StudentView view;
    private StudentDAO dao;

    public StudentController(StudentView view, StudentDAO dao) {
        this.view = view;
        this.dao = dao;
    }

    // Main loop: show menu, read choice, call the right method
    public void start() {
        boolean running = true;
        while (running) {
            int choice = view.showMenu();
            switch (choice) {
                case 1:
                    addStudent();
                    break;
                case 2:
                    viewAllStudents();
                    break;
                case 3:
                    searchStudent();
                    break;
                case 4:
                    updateStudent();
                    break;
                case 5:
                    deleteStudent();
                    break;
                case 6:
                    running = false;
                    view.showMessage("Bye!");
                    break;
                default:
                    view.showMessage("Invalid choice. Try again.");
            }
        }
    }

    private void addStudent() {
        Student s = view.readStudentDetails();

        // Simple validation (business rule lives in the controller)
        if (s.getName().isEmpty() || s.getEmail().isEmpty()) {
            view.showMessage("Name and email are required.");
            return;
        }
        if (s.getAge() <= 0) {
            view.showMessage("Age must be positive.");
            return;
        }

        if (dao.addStudent(s)) {
            view.showMessage("Student added successfully.");
        } else {
            view.showMessage("Could not add student.");
        }
    }

    private void viewAllStudents() {
        List<Student> list = dao.getAllStudents();
        view.showStudents(list);
    }

    private void searchStudent() {
        int id = view.readId();
        Student s = dao.getStudentById(id);
        if (s == null) {
            view.showMessage("No student found with id " + id);
        } else {
            view.showStudent(s);
        }
    }

    private void updateStudent() {
        int id = view.readId();
        Student existing = dao.getStudentById(id);
        if (existing == null) {
            view.showMessage("No student found with id " + id);
            return;
        }

        view.showMessage("Enter new details:");
        Student updated = view.readStudentDetails();
        updated.setId(id);

        if (dao.updateStudent(updated)) {
            view.showMessage("Student updated successfully.");
        } else {
            view.showMessage("Could not update student.");
        }
    }

    private void deleteStudent() {
        int id = view.readId();
        if (dao.deleteStudent(id)) {
            view.showMessage("Student deleted successfully.");
        } else {
            view.showMessage("No student found with id " + id);
        }
    }
}
