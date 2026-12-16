package view;

import java.util.List;
import java.util.Scanner;

import model.Student;

// VIEW: everything the user SEES (print) and TYPES (Scanner) is here.
// No database code and no business rules here.
public class StudentView {

    private Scanner sc = new Scanner(System.in);

    public int showMenu() {
        System.out.println();
        System.out.println("===== Student Management =====");
        System.out.println("1. Add Student");
        System.out.println("2. View All Students");
        System.out.println("3. Search Student by ID");
        System.out.println("4. Update Student");
        System.out.println("5. Delete Student");
        System.out.println("6. Exit");
        System.out.print("Enter choice: ");
        return readInt();
    }

    public Student readStudentDetails() {
        System.out.print("Name   : ");
        String name = sc.nextLine().trim();
        System.out.print("Email  : ");
        String email = sc.nextLine().trim();
        System.out.print("Age    : ");
        int age = readInt();
        System.out.print("Course : ");
        String course = sc.nextLine().trim();
        return new Student(name, email, age, course);
    }

    public int readId() {
        System.out.print("Enter student id: ");
        return readInt();
    }

    public void showStudents(List<Student> list) {
        if (list.isEmpty()) {
            System.out.println("No students found.");
            return;
        }
        System.out.printf("%-5s %-20s %-25s %-5s %-10s%n", "ID", "NAME", "EMAIL", "AGE", "COURSE");
        for (Student s : list) {
            showStudent(s);
        }
    }

    public void showStudent(Student s) {
        System.out.printf("%-5d %-20s %-25s %-5d %-10s%n",
                s.getId(), s.getName(), s.getEmail(), s.getAge(), s.getCourse());
    }

    public void showMessage(String msg) {
        System.out.println(msg);
    }

    // Reads a whole line and converts it to int, so a wrong input does not crash the program
    private int readInt() {
        String line = sc.nextLine().trim();
        try {
            return Integer.parseInt(line);
        } catch (NumberFormatException e) {
            return -1;
        }
    }
}
