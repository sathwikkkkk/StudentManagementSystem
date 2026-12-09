import java.util.ArrayList;
import java.util.Scanner;

public class StudentManagementSystem {
    private static final ArrayList<Student> students = new ArrayList<>();
    private static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        boolean running = true;
        while (running) {
            System.out.println("\n=== Student Management System ===");
            System.out.println("1. Add student");
            System.out.println("2. View all students");
            System.out.println("3. Search student by ID");
            System.out.println("4. Update student");
            System.out.println("5. Delete student");
            System.out.println("0. Exit");
            System.out.print("Choose an option: ");

            switch (readInt()) {
                case 1 -> addStudent();
                case 2 -> viewStudents();
                case 3 -> searchStudent();
                case 4 -> updateStudent();
                case 5 -> deleteStudent();
                case 0 -> running = false;
                default -> System.out.println("Invalid option. Try again.");
            }
        }
        System.out.println("Thank you for using the system.");
        scanner.close();
    }

    private static void addStudent() {
        System.out.print("Enter student ID: ");
        int id = readInt();
        if (findById(id) != null) {
            System.out.println("A student with this ID already exists.");
            return;
        }
        System.out.print("Enter name: ");
        String name = scanner.nextLine().trim();
        System.out.print("Enter course: ");
        String course = scanner.nextLine().trim();
        System.out.print("Enter marks: ");
        double marks = readDouble();
        students.add(new Student(id, name, course, marks));
        System.out.println("Student added successfully.");
    }

    private static void viewStudents() {
        if (students.isEmpty()) {
            System.out.println("No student records found.");
            return;
        }
        for (Student student : students) System.out.println(student);
    }

    private static void searchStudent() {
        System.out.print("Enter student ID to search: ");
        Student student = findById(readInt());
        System.out.println(student == null ? "Student not found." : student);
    }

    private static void updateStudent() {
        System.out.print("Enter student ID to update: ");
        Student student = findById(readInt());
        if (student == null) {
            System.out.println("Student not found.");
            return;
        }
        System.out.print("New name: ");
        student.setName(scanner.nextLine().trim());
        System.out.print("New course: ");
        student.setCourse(scanner.nextLine().trim());
        System.out.print("New marks: ");
        student.setMarks(readDouble());
        System.out.println("Student updated successfully.");
    }

    private static void deleteStudent() {
        System.out.print("Enter student ID to delete: ");
        Student student = findById(readInt());
        if (student != null && students.remove(student))
            System.out.println("Student deleted successfully.");
        else
            System.out.println("Student not found.");
    }

    private static Student findById(int id) {
        for (Student student : students)
            if (student.getId() == id) return student;
        return null;
    }

    private static int readInt() {
        while (!scanner.hasNextInt()) {
            System.out.print("Please enter a whole number: ");
            scanner.next();
        }
        int value = scanner.nextInt();
        scanner.nextLine();
        return value;
    }

    private static double readDouble() {
        while (!scanner.hasNextDouble()) {
            System.out.print("Please enter a valid number: ");
            scanner.next();
        }
        double value = scanner.nextDouble();
        scanner.nextLine();
        return value;
    }
}